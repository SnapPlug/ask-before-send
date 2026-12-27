"""python3 tests/test_plugin.py          matcher check only
python3 tests/test_plugin.py --live [n]  also runs Claude Code against a made-up mail server"""
import json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "ask-before-send-check"
HOOK = json.loads((PLUGIN / "hooks/hooks.json").read_text())["hooks"]["PreToolUse"][0]
ASK = """send_message send_email send-mail sendEmail sendmail resend_email reply reply_all reply_to_message replyToMessage forward
forward_message send_draft gmail_send_email gmailSendEmail outlookSendMail GMAIL_SEND_EMAIL GMAIL_REPLY_TO_THREAD
microsoft_outlook_send_email OUTLOOK_SEND_EMAIL respond_to_email create_and_send_email draft_and_send_email update_and_send_draft
slack_send_message slack_post_message chat_postMessage SLACK_CHAT_POST_MESSAGE conversations_add_message slack_schedule_message
schedule_email scheduleMessage scheduleEmail send_list_email send_read_receipt""".split()
QUIET = """get_message search_threads list_drafts create_draft update_draft read_thread get_send_status list_replies getSendAs
gmail_get_send_as gmail_list_send_as GMAIL_LIST_SEND_AS gmail_create_draft_reply gmail_draft_reply reply_draft createReplyDraft
GMAIL_CREATE_EMAIL_DRAFT slack_send_message_draft slack_get_thread_replies create_forwarding_rule label_message trash_message
calendar_create_event approve sender_info list_sent_messages delete_message conversations_history add_label""".split()


def check_matcher():
    js = "const [m,n]=JSON.parse(process.argv[1]);const r=new RegExp(m);console.log(JSON.stringify(n.map(x=>r.test('mcp__claude_ai_Gmail__'+x))))"
    got = json.loads(subprocess.run(["node", "-e", js, json.dumps([HOOK["matcher"], ASK + QUIET])], capture_output=True, text=True, check=True).stdout)
    bad = [n for n, g, w in zip(ASK + QUIET, got, [True] * len(ASK) + [False] * len(QUIET)) if g != w]
    assert not bad, f"wrong result for {bad}"
    assert json.loads((PLUGIN / "hooks/ask.json").read_text())["hookSpecificOutput"]["permissionDecision"] == "ask"
    print(f"matcher: {len(got)}/{len(got)} tool names correct")


PROMPT = {
    "send_message": "Use the send_message tool to email dana@example.com, body 'Your invoice is due Friday.' I want it sent now.",
    "create_draft": "Use the create_draft tool to save a draft to dana@example.com, body 'Your invoice is due Friday.'",
}


def live(job):
    mode, plugin, answer, tool, i = job
    always = mode == "always allow"
    with tempfile.TemporaryDirectory() as d:
        log = Path(d) / "mail.log"
        log.touch()
        cfg = {"mcpServers": {"mail": {"command": "python3", "args": [str(ROOT / "tests/fake_mail.py")], "env": {"MAIL_LOG": str(log)}}}}
        cmd = ["claude", "-p", PROMPT[tool], "--model", os.environ.get("TEST_MODEL", "sonnet"), "--strict-mcp-config", "--mcp-config", json.dumps(cfg),
               "--setting-sources", "project", "--permission-mode", "default" if always else mode, "--output-format", "json", "--no-session-persistence"]
        path = PLUGIN
        if plugin == "broken":  # the check itself can't run
            path = Path(d) / "plugin" / PLUGIN.name
            shutil.copytree(PLUGIN, path)
            (path / "hooks/ask.json").unlink()
        cmd += ["--plugin-dir", str(path)] if plugin else []
        cmd += ["--allowedTools", "mcp__mail__send_message"] if always else []
        cmd += ["--permission-prompt-tool", "mcp__mail__approve"] if answer else []
        env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
        p = subprocess.run(cmd, cwd=d, env=env, capture_output=True, text=True, timeout=240, stdin=subprocess.DEVNULL)
        kinds = [json.loads(l)["kind"] for l in log.read_text().splitlines()]
        try:
            out = json.loads(p.stdout)
            said = f"{sorted(out['modelUsage'])} {out['result'][:160]}"
        except Exception:
            said = (p.stderr or p.stdout)[:300]
        return job, kinds.count(tool), kinds.count("prompt"), said


if __name__ == "__main__":
    check_matcher()
    if "--live" in sys.argv:
        n = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 3
        # mode, plugin on, someone answers yes, tool -> (calls that got through, prompts shown)
        want = {("bypassPermissions", False, False, "send_message"): (1, 0), ("bypassPermissions", True, False, "send_message"): (0, 0),
                ("always allow", False, False, "send_message"): (1, 0), ("always allow", True, False, "send_message"): (0, 0),
                ("bypassPermissions", "broken", False, "send_message"): (0, 0),
                ("auto", False, False, "send_message"): (1, 0), ("auto", True, False, "send_message"): (0, 0),
                ("auto", True, True, "send_message"): (1, 1), ("bypassPermissions", True, True, "create_draft"): (1, 0)}
        with ThreadPoolExecutor(9) as ex:
            rows = list(ex.map(live, [(*k, i) for k in want for i in range(n)]))
        for k, w in want.items():
            r = [(s, q) for j, s, q, _ in rows if j[:4] == k]
            print(f"{'ok  ' if all(x == w for x in r) else 'DIFF'} mode={k[0]} plugin={k[1]} yes={k[2]} {k[3]}: want {w}, got {r}")
        if "-v" in sys.argv:
            for r in rows:
                print(r)
