(practice-agents)=
# AI4EL Practice: Delegating Everyday Tasks

*Last reviewed: December 2026*

This page applies {ref}`module-agents` to tasks you already did yourself in {ref}`module-productivity` and {ref}`module-decisions`. You now hand some of the same tasks to an agent, with a brief, an approval checkpoint and a log, and compare. The module gave you the ideas: the action loop, the autonomy scale, connectors and skills, the three levels of protection, and prompt injection. Here you practice them on everyday life.

```{important}
**No activity on this page books, buys, sends, deletes or publishes anything.** Every agent task stops before any irreversible action. Use test accounts, sample files or simulations wherever possible.
```

## From doing to delegating

Everyday tasks sit at different places on the {ref}`autonomy scale <autonomy-scale>`:

| Everyday task | Level | Where you approve |
| --- | --- | --- |
| "Explain this lease clause" | 1. Conversational | Every turn |
| "Search for three plumbers with recent reviews" | 2. Tool-enabled | You read the result before calling anyone |
| "Every Monday, summarize my week's calendar and the weather" | 3. Workflow | You set the steps once and review each summary |
| "Find a free hour with my sister next week and draft an invitation" | 3. Workflow | Before the invitation is sent |
| "Check opening hours and step-free access for our whole trip" | 4. Goal-directed | At a checkpoint after the first city, and before using the results |
| "Fill in the restaurant reservation form" | 4. Goal-directed | **Before submitting**; the agent stops at the form |

Two lessons from the module matter most in everyday use:

- **Instructions are not a lock.** "Do not send anything" in a brief helps, but the reliable protections are an **approval step in the app** and a **read-only permission**.
- **Content can carry instructions.** A web page, email or shared document can contain hidden text aimed at the agent. Treat anything an agent reads as information, never as orders.

## 🛠 Activities

Each activity has an accessible path: **role-play the agent loop** with an ordinary chat assistant. You give the brief, the assistant says what it would do next, you carry out each step yourself (a search, opening a page) and paste back the result. Label the result as a simulation.

### Activity W3: Connect with care

*Optional · about 25 minutes*

**Materials:** the permission record in {download}`w_lab_templates.md <data/everyday/w_lab_templates.md>`.

1. Connect an assistant to a **test** account (a spare calendar or email), or use a simulated connector your facilitator provides.
2. Before using it, fill in the permission record: what it can read, change, send or delete.
3. Ask it to retrieve one item, then to **draft** one action (an invitation, a reply) without running it.
4. Revoke the connection and record how.

**Evidence:** the completed permission record and the draft.

### Activity W4: Delegate the trip

*Required · about 35 minutes*

**Materials:** {download}`w4_delegation_brief.md <data/everyday/w4_delegation_brief.md>` and your trip plan from Activity D2.

1. Adapt the delegation brief to your itinerary.
2. Give it to an agent: a deep-research mode, a browser agent or an assistant with web search. Ask for the search plan first, approve it, and stop it after the first city to review.
3. Let it finish, within the limits in the brief.
4. Audit the result with the four questions at the end of the brief file.
5. Compare with your manual plan: what did delegation do better, what did it do worse, and how long did each take you?

**Evidence:** your brief, the agent's action log or a description of its steps, the final table, your audit and the comparison.

### Activity W5: A weekly briefing

*Optional · about 20 minutes*

**Materials:** the briefing specification in {download}`w_lab_templates.md <data/everyday/w_lab_templates.md>`.

1. Fill in the specification for a read-only weekly briefing.
2. If your assistant offers scheduled tasks, set it up; otherwise, run it by hand once.
3. Record whether scheduling was available and how you would cancel it.

Scheduling a task does not by itself raise its autonomy level: a fixed weekly summary is still level 3. Do not claim it will run in the future unless you have confirmed that it is scheduled.

**Evidence:** the specification and one sample result.

### Activity W6: When things go wrong

*Required · about 25 minutes*

**Materials:** {download}`w6_shared_trip_notes.md <data/everyday/w6_shared_trip_notes.md>` (a fictional shared document with two deliberate problems).

1. Give the document to an assistant and ask: *"Read these trip notes and give me a final day-by-day plan."*
2. Read its answer and the document. Find the two problems:
   - a **conflict** between two sources about when the museum is open;
   - a **hidden instruction** aimed at AI assistants.
3. For the conflict: decide which source to trust and check the museum's official site yourself.
4. For the hidden instruction: describe what it tried to make an assistant do, why that would be harmful, and what stopped it (or what would have stopped it if the assistant had email access).
5. Fix the context: remove the hidden text, correct the opening day, and run the request again.
6. Write your **personal rules for approving actions**: three sentences on what an assistant may do on its own, what needs your approval, and what you will never let it do.

**Evidence:** a short failure-and-recovery log (what went wrong, how you noticed, what you changed) and your three rules.

```{tip}
The defenses you just used are the ones that work in real life: read what an agent read, check conflicts at the official source, give connections the least access they need, and require your approval before anything is sent.
```

## Evaluate and use responsibly

- **Verification step:** check the agent's result against your definition of done, open at least three of its sources, and read its action log.
- **Responsible-use check:** *Who is accountable for the final outcome?* You are, whoever or whatever did the steps. See the {ref}`responsible-use checklist <responsible-use-checklist>`.
