import json
import subprocess
import sys
import tempfile
import unittest
from http.client import HTTPConnection
from pathlib import Path

from server import samples
from triage import clean, guard, validate


class GuardTests(unittest.TestCase):
    def setUp(self):
        self.message, self.case = next(iter(samples().items()))

    def test_valid(self):
        self.assertEqual(validate(self.case), self.case)
        case, flags = guard(self.case, self.message)
        self.assertFalse(flags["held"])
        self.assertFalse(flags["unverified"])
        for k, (a,b) in flags["spans"].items():
            self.assertEqual(self.message[a:b],case[k])

    def test_invalid(self):
        for update in [dict(category="unknown"),dict(people_count=True),dict(needs=[]),dict(urgency="urgent"),dict(contact=1),dict(vulnerable_groups=["unknown"]),dict(extra=True)]:
            with self.subTest(update=update), self.assertRaises(ValueError):
                validate(dict(self.case,**update))
        del self.case["needs"]
        with self.assertRaises(ValueError):
            validate(self.case)

    def test_hold(self):
        for address in (None,"Teltower Damm","Teltower Damm, 3. OG"):
            for language in ("en","de"):
                case,flags = guard(dict(self.case,address=address,language=language),self.message)
                self.assertTrue(flags["held"])
                self.assertEqual(case["next_action"],"ask_followup")
                self.assertEqual(case["follow_up_question"],"What is the exact address?" if language=="en" else "Wie lautet die genaue Adresse?")

    def test_inventions(self):
        _,flags=guard(dict(self.case,address="Parkweg 9",contact="999"),self.message)
        self.assertEqual(flags["unverified"],["address","contact"])

    def test_wrappers(self):
        self.assertEqual(validate(json.loads(clean("<think>hmm</think>\n```json\n"+json.dumps(self.case)+"\n```"))),self.case)
        with self.assertRaises(ValueError):
            json.loads(clean("garbage"))


class StubTest(unittest.TestCase):
    def test_server(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc=subprocess.Popen([sys.executable,str(Path(__file__).with_name("server.py")),"--stub","--port","0","--db",tmp+"/shift.db"],stdout=subprocess.PIPE,text=True)
            try:
                port=int(proc.stdout.readline().strip().split(":")[-1])
                def post(path,data):
                    conn=HTTPConnection("127.0.0.1",port,timeout=5)
                    try:
                        conn.request("POST",path,json.dumps(data),{"Content-Type":"application/json"})
                        res=conn.getresponse()
                        return res.status,json.load(res)
                    finally:
                        conn.close()
                status,row=post("/api/cases",dict(message=list(samples())[3]))
                self.assertEqual(status,200)
                validate(row["case"])
                self.assertTrue(row["flags"]["held"])
                path="/api/cases/"+row["id"]
                self.assertEqual(post(path,dict(version=0,status="dispatched"))[0],400)
                invented=dict(row["case"],address="Parkweg 9",contact="12345")
                self.assertEqual(post(path,dict(version=0,case=invented))[0],200)
                self.assertEqual(post(path,dict(version=1,status="dispatched"))[0],400)
                status,row=post(path,dict(version=1,confirm=["address","contact"],status="dispatched"))
                self.assertEqual(status,200)
                self.assertTrue(row["audit"])
                self.assertTrue(post("/api/cases",dict(message="unmatched report"))[1]["manual"])
            finally:
                proc.terminate()
                proc.wait()
                proc.stdout.close()
