import argparse
import csv
import io
import json
import re
import sqlite3
import time
import uuid
from datetime import datetime, timezone
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from triage import ENUMS, GROUPS, KEYS, clean, exact, guard

APP = Path(__file__).resolve().parent
ROOT = APP.parent
PROMPT = ROOT / "runs/laptop-case/dataset-uploads/root-frozen/job_description.json"
PHONE = ROOT / "datasets/phone-urgency/job_description.json"
FIELD = "http://127.0.0.1:8081"
STATUS = ["new", "followup", "dispatched", "referred", "closed"]


def now():
    return datetime.now(timezone.utc).isoformat()


def samples():
    rows = {}
    for line in (ROOT / "datasets/laptop-case/train.jsonl").read_text().splitlines()[:3]:
        user, answer = json.loads(line)["messages"]
        rows[user["content"]] = json.loads(answer["content"])
    base = list(rows.values())[0]
    rows["My dad's oxygen battery is almost empty. Please send help!"] = dict(base, address=None, contact=None, language="en")
    rows["Where can we pick up drinking water?"] = dict(base, category="supplies", urgency="medium", address=None, contact=None, people_count=None, vulnerable_groups=[], needs=["drinking water"], next_action="refer_to_resource", language="en")
    return rows


def request(url, path, data=None):
    target = urlsplit(url)
    conn = HTTPConnection("127.0.0.1", target.port or 80, timeout=120 if data else 1)
    try:
        conn.request("POST" if data else "GET", path, json.dumps(data).encode() if data else None, {"Content-Type": "application/json"})
        res = conn.getresponse()
        if res.status != 200:
            raise ValueError("Model unavailable")
        return json.load(res)
    finally:
        conn.close()


def healthy(url):
    try:
        request(url, "/health")
        return True
    except Exception:
        return False


def infer(url, prompt, message, tokens):
    body = dict(model="local", temperature=0, max_tokens=tokens, messages=[
        dict(role="system", content=json.loads(prompt.read_text())["task_description"]),
        dict(role="user", content=message)])
    return request(url, "/v1/chat/completions", body)["choices"][0]["message"]["content"]


class Handler(BaseHTTPRequestHandler):
    def send(self, body, mime="application/json", status=200):
        data = json.dumps(body, ensure_ascii=False).encode() if mime == "application/json" else body
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'self'; frame-ancestors 'none'; object-src 'none'")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/api/config":
            return self.send(dict(samples=list(fixtures), enums=ENUMS, groups=GROUPS, keys=KEYS, statuses=STATUS,
                                  health="stub" if opts.stub else "connected" if healthy(opts.model_url) else "unreachable", field=healthy(FIELD)))
        if self.path in ("/api/cases", "/shift.json", "/shift.csv"):
            with sqlite3.connect(opts.db) as db:
                rows = [json.loads(v) for v, in db.execute("select data from cases order by rowid")]
            if self.path == "/shift.csv":
                buf = io.StringIO()
                writer = csv.writer(buf)
                keys = ["id", "time", "status", "message", *KEYS, "audit"]
                writer.writerow(keys)
                for row in rows:
                    fields = {**row, **(row["case"] or {})}
                    values = [fields.get(k) for k in keys]
                    writer.writerow([json.dumps(v, ensure_ascii=False) if isinstance(v,list) else "'"+v if isinstance(v,str) and v.lstrip().startswith(("=", "+", "-", "@")) else v for v in values])
                return self.send(buf.getvalue().encode("utf-8-sig"), "text/csv")
            return self.send(rows)
        files = {"/": ("index.html","text/html"), "/app.js": ("app.js","text/javascript"), "/style.css": ("style.css","text/css"), "/results.json": ("results.json","application/json; charset=utf-8")}
        if self.path in files:
            name, mime = files[self.path]
            return self.send((APP/"static"/name).read_bytes(), mime+"; charset=utf-8" if ";" not in mime else mime)
        self.send({}, status=404)

    def do_POST(self):
        if self.headers.get("Content-Type") != "application/json" or self.headers.get("Host") not in {f"127.0.0.1:{opts.port}", f"localhost:{opts.port}"}:
            return self.send({}, status=403)
        try:
            length = int(self.headers["Content-Length"])
            if not 0 < length <= 200000:
                raise ValueError("size")
            body = json.loads(self.rfile.read(length))
            if self.path == "/api/cases":
                message = body["message"]
                if not isinstance(message,str) or not message.strip():
                    raise ValueError("message")
                start = time.monotonic()
                row = dict(id=uuid.uuid4().hex, time=now(), message=message, case=None, flags={}, raw=None, status="new", audit=[], confirmed=[], version=0)
                try:
                    if body.get("field"):
                        label = clean(infer(FIELD, PHONE, message, 16))
                        if label not in ENUMS["urgency"]:
                            raise ValueError()
                        row["raw"] = label
                        row["field"] = label
                    else:
                        row["raw"] = json.dumps(fixtures.get(message),ensure_ascii=False) if opts.stub else infer(opts.model_url,opts.prompt,message,400)
                        row["case"], row["flags"] = guard(json.loads(clean(row["raw"])), message)
                except Exception:
                    row["manual"] = True
                row["latency"] = round(time.monotonic()-start,2)
                with sqlite3.connect(opts.db) as db:
                    db.execute("insert into cases values (?,?)",(row["id"],json.dumps(row)))
            elif re.fullmatch(r"/api/cases/[0-9a-f]{32}",self.path):
                with sqlite3.connect(opts.db) as db:
                    db.execute("begin immediate")
                    row = json.loads(db.execute("select data from cases where id=?",(self.path.split("/")[-1],)).fetchone()[0])
                    if row["version"] != body["version"]:
                        return self.send({},status=409)
                    if "field" in body:
                        if "field" not in row or body["field"] not in ENUMS["urgency"]:
                            raise ValueError("urgency")
                        row["audit"].append(dict(time=now(), field="urgency", before=row["field"], after=body["field"]))
                        row["field"] = body["field"]
                    if "case" in body:
                        old = row["case"] or {}
                        new, flags = guard(body["case"],row["message"])
                        if row["flags"].get("held") and not exact(new["address"]):
                            flags["held"] = True
                        for k in KEYS:
                            if old.get(k) != new[k]:
                                row["audit"].append(dict(time=now(),field=k,before=old.get(k),after=new[k]))
                                if k in row["confirmed"]:
                                    row["confirmed"].remove(k)
                        row.update(case=new,flags=flags,manual=False)
                    for k in body.get("confirm",[]):
                        if k in row["flags"].get("unverified",[]) and k not in row["confirmed"]:
                            row["confirmed"].append(k)
                            row["audit"].append(dict(time=now(),confirmed=k,value=row["case"][k]))
                    status = body.get("status",row["status"])
                    if status not in STATUS:
                        raise ValueError("status")
                    if status=="dispatched" and (not row["case"] or not exact(row["case"]["address"]) or set(row["flags"]["unverified"])-set(row["confirmed"])):
                        raise ValueError("dispatch")
                    row["status"]=status
                    row["version"]+=1
                    db.execute("update cases set data=? where id=?",(json.dumps(row),row["id"]))
            else:
                return self.send({},status=404)
            self.send(row)
        except (ValueError, TypeError, KeyError, IndexError):
            self.send({"error":"invalid"},status=400)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stub",action="store_true")
    parser.add_argument("--model-url",default="http://127.0.0.1:8080")
    parser.add_argument("--port",type=int,default=8000)
    parser.add_argument("--prompt",type=Path,default=PROMPT)
    parser.add_argument("--db",default=str(APP/"shift.sqlite3"))
    opts = parser.parse_args()
    if not re.fullmatch(r"http://(?:127\.0\.0\.1|localhost)(?::\d+)?/?",opts.model_url):
        parser.error("Use a loopback model URL")
    fixtures = samples()
    with sqlite3.connect(opts.db) as db:
        db.execute("create table if not exists cases(id text primary key,data text not null)")
    server = ThreadingHTTPServer(("127.0.0.1",opts.port),Handler)
    opts.port = server.server_port
    print(f"Off the Grid · http://127.0.0.1:{opts.port}",flush=True)
    server.serve_forever()
