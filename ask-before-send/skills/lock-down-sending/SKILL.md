---
name: lock-down-sending
description: Walks the user through the Claude settings that control whether a connected email app can send without asking, then a safe test with their own address. Use when the user asks how to stop Claude from sending email on its own, whether it's safe to connect their inbox, or how to check their email permissions.
---

# Lock down sending

Written instructions lower the risk of an unwanted email. Settings are what can block it. Help the user check their own settings, one step at a time, in plain words. You can't see or change these settings, so ask what they see and don't claim that a setting is on.

## 1. Ask two things

- Which email app is connected, for example Gmail?
- Should Claude only write drafts, or send after a yes?

## 2. Tool permissions

Ask them to open their connectors, select the email app, and find its tool permissions.

| Tool | Drafts only (safest start) | Send after a yes |
| --- | --- | --- |
| Send, reply, forward | Blocked | Needs approval |
| Move to trash, mark as spam | Blocked | Needs approval |
| Create a draft | Needs approval | Needs approval |

Some screens say "Always ask" instead of "Needs approval". Tell them not to choose "Always allow" for any of these. When a prompt appears later, "Allow once" is the safer answer.

These names come from Claude's Gmail help pages, checked on December 25, 2026. Other email apps may use different names, so go by what each tool does.

## 3. Permission mode

If their message box shows a permission mode, suggest Manual for email work. In Auto, Claude may use a "Needs approval" tool without asking unless an automated check flags it, and that check can miss things. Tell them never to choose "Skip all approvals".

## 4. Scheduled tasks

Scheduled tasks can have their own approval setting. Ask them to set any task that uses email to Manual and to remove email tools from anything always allowed.

## 5. Test with their own address

Ask for an email address that belongs to them. Never use a customer's address. Ask them to say "send a test email to my own address", then try to send one short message with the subject "Permission test".

- **Set to Blocked:** nothing should be sent, and the send tool may not be available at all.
- **Set to Needs approval:** a permission prompt should appear. Ask them to decline it.
- **You only asked in the chat:** that isn't the setting at work. Only a permission prompt or a blocked tool shows that the setting is on.
- **It was sent with no prompt:** say so plainly and go back to steps 2 and 3.

One test covers one app in the place where they ran it. Don't call the setup safe because of it. Menus change, so if their screen looks different, point them to Claude's help pages instead of guessing.
