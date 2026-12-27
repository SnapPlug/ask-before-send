# Ask Before Send

A free Claude plugin that makes Claude ask you before a connected app sends an email or message.

- What it does, where it works, and what it can't do: [plugin README](ask-before-send/README.md)
- Plugin files: [`ask-before-send/`](ask-before-send)
- Tests, with a made-up mail server that never sends anything: [`tests/`](tests)

## Install in Claude Code

```
/plugin install ask-before-send --marketplace SnapPlug/ask-before-send
```

## Run the tests

Needs Python 3 and Node.js.

```
python3 tests/test_plugin.py            # tool-name check
python3 tests/test_plugin.py --live 3   # also runs Claude Code, uses your Claude plan
```
