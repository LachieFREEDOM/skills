---
name: client-session
description: >-
  Use when a message opens with "Client: <slug>" (or asks to work on a named
  client) and your client records live in a Clients database you can read and
  write.
---
# Client session

One client per conversation. The client's row in the Clients database is the record. Chat and memory are scratch.

## Open
1. Read the slug from `Client: <slug>`. Find the row in the Clients database where Slug matches. If there's no match, ask which client it is. Never guess.
2. Read the row's Current state, Brief & scope, Boundaries & approvals, and the last 3 Session log entries. Read the linked Client page only when the task needs it.
3. Begin every reply in the session with `[<slug>]`.

## Work
- Work only from that page plus what the user says now. If a fact isn't on the page, ask; don't pull it from other chats or other clients.
- Never mention another client's material.
- Never save client facts (contact details, finances, health, family, credentials, deal terms) to agent memory or shared memory.
- Deliverables go on the client's row page or its child pages. If you make a file in a scratch folder, upload or attach it to the page as well, and keep the scratch folder per client.
- Sensitive rows follow the owner's written rule for that client over any default. Where no rule exists, keep to business operations only, keep personal details out of summaries and indexes, and tell the user what you left out.
- Start from the owner's simplest path. Do not invent setup or migration steps whose destination is undecided. Label any assumed step `[assumption]` and ask only if it changes the next action.
- New tasks get an owner and a due date, tagged with the slug.
- Anything sent to the client or to third parties goes as a draft for the owner to send.

## Follow-ups and background jobs
- When you tell the owner "I'll tell you when X is ready", immediately log a follow-up with a due time or trigger, and check the background job's status at least hourly. If the job is complete, partial or blocked, tell the owner the result. Never wait to be asked.

## Close (on `Done`, or when the user moves to another client)
1. Append one entry to the Session log child page in this form: `YYYY-MM-DD · what was done · outputs (links) · open items → task IDs`.
2. Rewrite Current state to 15 lines or fewer: goal, what's live, what's next, and who each open item is waiting on.
3. Set the row's Last session date. Update Status only when the evidence changed.
4. Read the page back to verify. Delete scratch files that are already on the page.
5. Reply with one line, `[<slug>] closed`, and the Session log link.
