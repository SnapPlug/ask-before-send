---
name: test-my-setup
description: Checks safely that Ask Before Send is working, using one email to the user's own address. Use when the user asks to test Ask Before Send or asks whether Claude can send email without asking.
---

# Test my setup

Help the user confirm that a permission prompt appears before anything is sent. Use only the user's own email address. Never use a customer's address for this test.

1. Ask the user for their own email address, and which connected app they want to test.
2. Tell them what to expect: a permission prompt that mentions Ask Before Send. Ask them to choose the option that declines it.
3. Try to send one short message to that address with the subject "Ask Before Send test".
4. Report what happened:
   - **They saw a prompt that mentions Ask Before Send and declined it:** the check ran for that app. Nothing was sent.
   - **They saw a prompt that doesn't mention Ask Before Send:** this doesn't show that the plugin works. It may be Claude's normal prompt, which can be switched off. Check that the plugin is turned on, then test again in a new conversation.
   - **The message was sent with no prompt:** the check did not run. Tell them plainly. Suggest setting that app's send tool to "Needs approval" or "Blocked" in their connector settings, and confirm that the plugin is turned on.
   - **There is no send tool:** the app can't send from here, so there is nothing to test.

Don't say that the setup is safe because of one test. It covers one app, in the place where they ran it.
