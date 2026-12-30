# Ask Before Send

Free Claude plugins that keep you in charge of what Claude sends.

| Plugin | What it does | How |
| --- | --- | --- |
| [`ask-before-send`](ask-before-send/README.md) | Claude shows you each message, and who it's for, before it goes out | Written instructions (a skill) |
| [`ask-before-send-check`](ask-before-send-check/README.md) | A permission prompt appears when a connected app is about to send | A hook that runs before common send tools |

Start with the first. The second is an optional add-on. It runs one small command on your computer, so read its README first.

## Install in Claude Code

Needs version 2.1.275 or later.

```
/plugin install ask-before-send --marketplace SnapPlug/ask-before-send
```

## Check your settings too

Written instructions lower the risk of an unwanted email. Settings are what can block it. The [email permissions guide](email-permissions.md) takes you through them, one step at a time.

## Run the tests

Needs Python 3 and Node.js. The mail server is made up and never sends anything.

```
python3 tests/test_skill.py 10          # with and without the skill, uses your Claude plan
python3 tests/test_plugin.py            # tool names the add-on covers
python3 tests/test_plugin.py --live 3   # the add-on in Claude Code, uses your Claude plan
```
