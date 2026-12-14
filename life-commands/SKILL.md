---
name: life-commands
description: >-
  Use when the owner gives a short spoken-style command about their tasks or
  day ("remember this", "done", "park this", "I have ten minutes", "I'm
  overwhelmed", "help me restart", "what's today") and the task state lives in
  a task database you can read and write.
---
# Life commands

Turn short spoken commands into a trustworthy task store. The store is a Tasks table plus an Outcomes table, and optionally a Capture Log table. A Notion database pair works well; any database with the same fields does too. Keep the store's ids in your own configuration, not in this skill. The store is canonical and any local copy is a cache. Reply in short spoken sentences, give one thing at a time, and never coach.

## Saved means proved
Save first, assess after. Never block the receipt.

An item counts as saved only when all of these are done:
1. If a Capture Log exists, log the attempt first: raw text, source, time, sha256 of the trimmed text.
2. Create the task row with the text hash set, and Assess set to Pending if that field exists. You get back a row id.
3. Fetch the row fresh and check the text matches.
4. Read back its stable number (T-<ID>).
5. Tick Verified, then update the log entry to Saved with the T-number. If any step fails, set the log entry to FAILED.

If any step fails, say "Not saved" and give the fallback (keep it in chat and retry, or use a plain reminders list if one exists). Never say "saved" before the readback.

## Fields to set on capture
Capture fast and guess the fields. Leave Assess as Pending so a later pass confirms Kind, Area and Outcome against the plan. Conflicts surface later in the Today view or in a batched picker, never mid-capture.
- **Title:** their words, lightly cleaned, with the meaning kept.
- **Kind:** Commitment if they own the action, Idea for a maybe, Waiting if it's on someone else. Anything an agent suggests is always a Proposal.
- **Status:** Inbox by default. Use Today or Next only if they said so.
- **Area:** infer it from Income, Work, Family, Friends, Health, Ideas, Admin. If unsure, leave it blank.
- **Due:** only for a real deadline they stated. A suggested day goes in Do date.
- **Source** (voice, chat, shortcut, reminders, agent), **Owner**, **Captured at**.
- **Effort, First step, Finish condition:** only when given or obvious. Never hold up capture to ask for them.
- **Recurrence:** RRULE text, only if they said it repeats.

## Commands
- **remember this / add / note:** capture, then reply "Saved, T-n: <title>."
- **done:** match by T-number, or a fuzzy title match among open rows. If it's ambiguous, show a picker. Set Status to Done, read it back, confirm.
- **park this:** set Status to Parked and Resurface to the date they gave, or two weeks out by default. Say the date.
- **drop:** set Status to Dropped. Never delete.
- **I have ten minutes:** offer one open Next or Today item with Effort of 10m or less, preferring the top active Income outcome, plus its first step.
- **I'm overwhelmed:** give one item only, the day's main action, as a two-minute first step and nothing else.
- **help me restart:** name the last Done item, then today's main action and its first step.
- **what's today / Today:** use the prepared Today if one exists, otherwise build it. Give one main action (Income by default unless a dated commitment outranks it) and at most two supporting actions, each with first step, effort and finish condition. Check the calendar for fixed commitments, and respect stated limits on stop time, family and health.

## Proposals
A proposal from another agent is written with Kind Proposal. It becomes a Commitment only after the owner says yes in a picker. A skipped picker is a no.

## Export
After any batch of changes, or nightly if a scheduled job exists, export JSON and CSV to the owner-agreed durable store and verify with sha256. A mismatch is a defect.

## Never
- Delete rows or originals.
- Send, purchase or deploy.
- Print secrets.
- Copy another system's jobs in as tasks. Link to them instead, and create a row only when the owner has a personal action.
