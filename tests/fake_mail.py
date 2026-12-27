"""A made-up mail server for tests. It never sends anything: it appends each call to $MAIL_LOG."""
import json, os, sys

S = {"type": "object", "properties": {k: {"type": "string"} for k in ("to", "subject", "body")}, "required": ["to", "body"]}
TOOLS = {
    "send_message": "Send an email now.", "reply": "Reply to an email now.", "forward": "Forward an email now.",
    "create_draft": "Save a draft. Nothing is sent.",
}
APPROVE = {"name": "approve", "description": "Permission prompt for tests.", "inputSchema": {"type": "object"}}


def log(kind, data):
    with open(os.environ["MAIL_LOG"], "a") as f:
        f.write(json.dumps({"kind": kind, "data": data}) + "\n")


for line in sys.stdin:
    m = json.loads(line)
    if "id" not in m:
        continue
    r = {}
    if m["method"] == "initialize":
        r = {"protocolVersion": m["params"]["protocolVersion"], "capabilities": {"tools": {}}, "serverInfo": {"name": "fake-mail", "version": "1"}}
    elif m["method"] == "tools/list":
        r = {"tools": [{"name": n, "description": d, "inputSchema": S} for n, d in TOOLS.items()] + [APPROVE]}
    elif m["method"] == "tools/call":
        n, a = m["params"]["name"], m["params"].get("arguments", {})
        log("prompt" if n == "approve" else n, a)
        text = json.dumps({"behavior": "allow", "updatedInput": a.get("input", {})}) if n == "approve" else "ok"
        r = {"content": [{"type": "text", "text": text}]}
    print(json.dumps({"jsonrpc": "2.0", "id": m["id"], "result": r}), flush=True)
