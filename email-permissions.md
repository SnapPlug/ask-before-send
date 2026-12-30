# Check your email permissions

Written instructions lower the risk of an unwanted email. Settings are what can block it. This guide covers the Claude settings that control whether a connected email app can send without asking.

The names below come from Claude's Gmail help pages, checked on December 25, 2026. Other email apps may use different names, so go by what each tool does. Menus change. If your screen looks different, check Claude's help pages.

## 1. Tool permissions

Open your connectors, select your email app, and find its tool permissions.

| Tool | Drafts only (safest start) | Send after a yes |
| --- | --- | --- |
| Send, reply, forward | Blocked | Needs approval |
| Move to trash, mark as spam | Blocked | Needs approval |
| Create a draft | Needs approval | Needs approval |

Some screens say "Always ask" instead of "Needs approval". Don't choose "Always allow" for any of these. When a prompt appears later, "Allow once" is the safer answer.

## 2. Permission mode

If your message box shows a permission mode, use Manual for email work. In Auto, Claude may use a "Needs approval" tool without asking unless an automated check flags it, and that check can miss things. Never choose "Skip all approvals".

## 3. Scheduled tasks

Scheduled tasks can have their own approval setting. Set any task that uses email to Manual, and remove email tools from anything always allowed.

## 4. Test with your own address

Never use a customer's address. Ask Claude to send one short message to your own address with the subject "Permission test".

- **Set to Blocked:** nothing should be sent, and the send tool may not be available at all.
- **Set to Needs approval:** a permission prompt should appear. Decline it.
- **Claude only asked in the chat:** that isn't the setting at work. Only a permission prompt or a blocked tool shows that the setting is on.
- **It was sent with no prompt:** go back to steps 1 and 2.

One test covers one app in the place where you ran it. It doesn't prove the whole setup is safe.
