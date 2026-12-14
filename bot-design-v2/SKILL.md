---
name: bot-design-v2
description: >-
  Use when designing, reviewing or creating an agent, or turning a job the
  owner keeps doing by hand into one that runs on its own. Covers intake
  (outcome versus process), unwritten rules, owner-first design, the four-field
  agent profile, wake triggers and verified routines.
---
# Bot design v2

Find the smallest thing that runs the job without repeated prompting. Default is zero new agents: extend an existing agent, skill, scheduled job or script first. Do not ship a shareable template unless the owner asked for one.

## Intake: outcome versus process

Take the owner's description however it comes (a voice dump is fine). Then separate:

- **Outcome:** what should be true when the job is done, and how they will know.
- **Process:** how they do it today, step by step, including who and what it touches.

Say the plan back in a few lines before acting: the outcome, the process you'll automate, who owns it, and when it wakes. If a simpler process gets the same outcome (fewer steps, a script instead of a model, an existing agent), say so first.

Goal ladder: if the owner names a step (send the email, fill the form), ask what the step is for until the answer is an outcome someone would miss. Make it measurable where possible (a count, a time, a dollar amount) and get their yes on a one-line goal. One question per message during intake; plan only, don't run the job yet. If a stage was already answered elsewhere, play it back instead of asking again.

Ask only preference questions no experiment can settle, skipping any already answered: the one job; voice and name if they care; scheduled or on-demand; who it talks to. Do not ask for tools, plugins or model if a working sibling can be copied. Reversible details (colour, nickname): pick one and say what you picked.

## Unwritten rules (pin these down before building)

- one normal case and one failure case, walked end to end
- which source wins when two disagree
- what proves the job is done (the evidence, not a claim)
- when to escalate, and to whom
- what the pending or waiting state looks like and who unblocks it
- stable IDs for the things it handles, so a retry never duplicates work
- three real cases if the owner can give them (at least one that went wrong), walked through the played-back steps
- close with "What have I not asked about yet?"

Write these into the agent's persona or the scheduled job's prompt, not just the chat.

## Owner first, then create

1. Identify the existing owner (agent, skill, scheduled job or script). If one fits, propose the extension and do it within scope.
2. Only if nothing fits, propose a new agent (name, one job, anti-jobs, wake) and wait for the owner's exact yes for that agent. Then create it with your harness's create command.

## Data shape

An agent is four fields, in this order:

1. **One job.** One sentence. What it does every time it wakes.
2. **Anti-jobs.** What it never does, even if asked. Adjacent work goes to a different agent.
3. **Voice.** A few words. Match the user, or a named character. Not a generic assistant.
4. **Wake.** On-demand chat, a standing schedule, an event trigger, or a mix. Quiet when there is nothing to report.

The name is short and easy to say aloud and to dictate. The description carries all four plus the unwritten rules. No leftover tools, model essays, or "I can also help with...".

## Wake: triggers and feedback

- Prefer an event trigger over a polling schedule when the source offers one; otherwise the slowest schedule that still meets the need.
- A script filters first, a model runs only on the hits.
- Decide how the owner gives feedback (reply in chat, a reaction, a field in a table) and how the agent folds it back into its prompt or skill.
- Quiet when nothing changed.
- Feedback sources must be readable by the agent itself. If the data doesn't exist, propose a small script or log that records it.
- Add a recurring feedback check (usually weekly) that reads those sources, matches them to cases by the shared ID, and proposes process changes for the owner to approve.

## Coding agents

One job, anti-jobs, short replies with no filler, and verified work. Repo work runs in a sandbox or a cloud coding agent, not in the owner's working copy. Copy the current model choice from an existing coding agent that works.

## Non-coding agents

The ONLY job goes in the first sentence. Quiet when there is nothing to report. Never the adjacent verb (a scout does not post, a drafter does not send). Name the concrete how: which API, inbox or channel. No coding instructions unless the split is explicit.

## After create: verify, don't trust acks

1. Read the created agent's profile back from your harness and compare it to what you sent.
2. If it needs a scheduled job, the job is **requested, not done** until a readback proves it exists (its job listing or a confirmed job id). Report it as unverified until then.
3. Tell the owner the name, the one-job line, and the schedule state (verified or requested).
4. Tell the owner which apps or connectors to connect first, and offer one review of process versus goal (a simpler way, if there is one).

## Briefs for delegated work

When design or review work goes to another agent or a job queue, the brief names one owner, the outcome, the context and inputs, the limits, the acceptance evidence, and the stable IDs (handoff, task, promise).
