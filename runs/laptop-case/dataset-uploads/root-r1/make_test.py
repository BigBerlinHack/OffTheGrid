"""Build test.jsonl for root-r1 from test smoke-2 (D2s): strip system msg + empty tools; apply team corrections."""
import json, sys
src, dst = sys.argv[1], sys.argv[2]
FIX = {  # row index in D2s test.jsonl -> field changes (team review 2026-11-28)
    110: {"next_action": "refer_to_resource", "follow_up_question": None},   # #12 insulin: the person can go to a resource
    21: {"address": None, "next_action": "ask_followup",                      # #14 missing child: not at the home address
         "follow_up_question": "Wo haben Sie Ihren Sohn zuletzt gesehen oder welchen Schulweg nimmt er?"},
}
out = []
for i, line in enumerate(open(src)):
    m = [x for x in json.loads(line)["messages"] if x["role"] != "system"]
    assert [x["role"] for x in m] == ["user", "assistant"], i
    a = json.loads(m[1]["content"])
    if i in FIX:
        print(f"row {i} before: {json.dumps(a, ensure_ascii=False)}")
        a.update(FIX[i]); print(f"row {i} after:  {json.dumps(a, ensure_ascii=False)}")
    out.append({"messages": [{"role": "user", "content": m[0]["content"]},
                             {"role": "assistant", "content": json.dumps(a, ensure_ascii=False)}]})
with open(dst, "w") as f:
    for r in out: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(out), "rows written")
