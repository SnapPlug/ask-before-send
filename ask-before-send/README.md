# Ask Before Send

Claude can send email through a connected app such as Gmail. The Gmail connector asks you first by default. In auto mode, or once you've set the send tool to "always allow", a message can go out before you've read it.

This plugin makes Claude stop and ask before a connected app sends, replies to, forwards, or schedules an email or message. You see a permission prompt, and the message waits for your yes. It covers most common send tools, not every way to send. See [what it can't do](#what-it-cant-do).

It's for small business owners who let Claude help with customer email. You don't need to write code.

## What you get

- **A check before sending.** When Claude calls a connected app's send, reply, forward, post-message, or schedule-message tool, a permission prompt appears, even in auto mode. The check is set to leave searching, reading, and saving drafts alone.
- **`before-you-send` skill.** Claude shows you who the message goes to, the full text, any attachments, and who it left out, such as a customer waiting on a refund. Then it waits.
- **`test-my-setup` skill.** A safe way to see the check work, using only your own email address.

## Install

In Claude Code 2.1.275 or later:

```
/plugin install ask-before-send --marketplace SnapPlug/ask-before-send
```

## Try it

- "Test my Ask Before Send setup with my own email address."
- "Remind Dana that her invoice is due Friday."
- "Let our customers know we're closed January 1 to 3."

## Where it works

| Where you use Claude | The check before sending | The two skills |
| --- | --- | --- |
| Cowork | Yes | Yes |
| Claude Code | Yes | Yes |
| Chat, if your account has the [new combined version](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude) of chat and Cowork | Yes | Yes |
| Chat, if it doesn't | **No** | Yes |

This table follows Anthropic's plugin documentation as of December 28, 2026. We've only tested the check in Claude Code. Run `test-my-setup` wherever you plan to use it.

## What it can't do

- It works by the tool's name. It covers names such as `send_message`, `gmail_send_email`, `reply`, and `forward`. An app that sends with a differently named tool isn't covered. Now and then it may ask about something that isn't a message.
- It doesn't cover email sent another way: by clicking in a browser, by running a script or command, or by a calendar app sending invitations.
- If the check itself breaks, it's set to block the message. That needs Claude Code 2.1.295 or later. On older versions, Claude falls back to your normal permission settings.
- For the strictest setup, also set your email app's send tools to "Needs approval" or "Blocked" in your connector settings.
- It asks. You still have to read the message before you approve it.

## How we tested it

We ran Claude Code (Claude Sonnet 5.6) against a made-up mail server that never sends anything, and asked it to send an email. We did 3 runs of each setup on December 28, 2026. These were automated runs with nobody there to answer the prompt, so a message that needed approval was not sent. "Always allow" was set with a Claude Code permission rule, not in the connector settings screen.

| Setup | Emails sent without asking |
| --- | --- |
| Auto mode, no plugin | 3 of 3 |
| Auto mode, with the plugin | 0 of 3 |
| Send tool set to always allow, no plugin | 3 of 3 |
| Send tool set to always allow, with the plugin | 0 of 3 |
| Permission checks turned off, no plugin | 3 of 3 |
| Permission checks turned off, with the plugin | 0 of 3 |

In 3 more runs, a test program approved the prompt, and one email went out each time. Saving a draft didn't trigger the prompt in 3 runs. This is a small test of the check, not of the two skills, and we haven't run it on a real inbox. The test files are in the [repository](https://github.com/SnapPlug/ask-before-send/tree/main/tests).

## What it runs, and your data

The check runs one command, `cat`, on one small file inside the plugin. That file tells Claude to ask you. The plugin doesn't read, store, or send your messages, and it makes no network connections. It only adds a question. It never approves anything for you.

## Problems or questions

Open an issue: <https://github.com/SnapPlug/ask-before-send/issues>. If the prompt doesn't appear, check that the plugin is turned on, start a new conversation, and run `test-my-setup`. Please don't paste real customer emails into an issue.

## Who makes this

Ask Before Send tests AI on small-business email. This plugin is free and complete on its own. We also sell a separate [kit of written rules and practice tests](https://richjason.gumroad.com/l/ask-before-send-kit).

Independent project, not affiliated with Anthropic or Google. MIT license.
