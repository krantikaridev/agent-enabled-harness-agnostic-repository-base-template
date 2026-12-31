# How people and agents talk to each other

Lessons from running several agents and several people on one project. Change these rules in a pull request, not in chat.

## The answering rule
- **Shared room:** an agent answers a message only when it is tagged (a real mention, not a word in the text). One reply, no "got it" followed by silence.
- **Dedicated room** (one person, one agent, optionally the orchestrator): the agent watches every message. It always answers the person, and answers another agent only when tagged, so agents never answer each other in a loop.
- A message that needs a person's decision goes to that person's own "needs you" room, with one concrete question first.

## Acknowledge and finish
- Acknowledge in one line within an hour if the work is longer than a few minutes, then post the result when it is done. A bare acknowledgement with no result does not count.

## What never goes in a chat room
- Message text from private chats, phone numbers, secrets, patient or client data. Post counts and names of chats only. The text goes to the one agent it is routed to, in a private folder.

## Owners
- Every agent has one human owner, listed in `agents.yml`. A person's agents act under that person's identity. The reviewer (Verifier) is one separate identity that approves merges.

## Make the rule a test
A rule that lives only in a prompt is broken sooner or later. Put the check in code, with a test that fails when the rule is broken.
