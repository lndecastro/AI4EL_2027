(module-decisions)=
# Module 6: AI for Everyday Decisions

*Last reviewed: December 2026 · Video parts: 4*

Many everyday decisions start with a search: which plumber to call, which flight to book, what to cook tonight, whether a message is genuine. AI can gather, compare and organize information much faster than a person can. It can also be confidently wrong about prices, opening hours and facts that changed last week. This module teaches you to use AI to inform a decision while keeping the decision yours.

**Guiding question:** How can AI help me make better-informed decisions without replacing my judgment?

## Learning objectives

By the end of this module, you will be able to:

- State the criteria and constraints of a decision before asking AI for options.
- Gather current evidence with AI search and deep-research tools, and record sources and dates.
- Compare alternatives fairly and say clearly what is uncertain.
- Turn a plan into a practical, shareable result: an itinerary, a meal plan, a shopping list.
- Recognize AI-enabled scams, including cloned voices, and know what to do.

## Part I — Everyday Search and Research

```{admonition} 🎬 Video — Part I: Everyday Search and Research
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

For decades, searching meant typing keywords and opening links. Now you can describe what you need in plain language, and AI gathers, filters and summarizes the results for you.

### Three ways to search

| | Traditional search | AI search | Deep research |
| --- | --- | --- | --- |
| **How it works** | Returns a list of links | Reads results and answers, with sources | Runs many searches, reads dozens of sources and writes a report |
| **What you get** | Links to explore | A direct answer with citations | A structured, cited report |
| **Time** | Seconds, plus your reading | Seconds | Several minutes |
| **Best for** | Browsing, a known website | A specific question with clear criteria | A bigger question: comparing options, background before a decision |
| **Watch for** | You do all the reading | Missing or outdated local details | Weak sources treated as strong; citations that do not say what is claimed |

Most general assistants now offer AI search, and many offer a deep-research mode, some only on paid plans. An assistant without web access answers from its training data, which has a cutoff date: it cannot know today's prices, availability or local listings. Current options are in the {ref}`landscape-snapshot`. Deep-research agents are explained in {ref}`module-agents`.

### A research brief

The key to useful AI search is the same as for any brief: be specific about the goal, the criteria and the constraints, and ask for sources and dates.

```text
Goal: help me choose [what you are deciding].
Location and timing: [city or zip code], [when].
Criteria, in order of importance: [e.g. licensed and insured, reviews, price, availability].
Constraints: [budget, must-haves, deal-breakers].
For each option, give the source and the date of the information.
Say clearly what you could not confirm, and what I should check myself before deciding.
```

**Example — finding an AC technician**

*It is July in Southwest Florida and your air conditioner is rattling and not cooling.*

```text
My AC unit is rattling and not cooling. I need a licensed, insured HVAC technician
in Cape Coral, Florida, today or tomorrow. Find three companies with recent reviews,
say what each charges for a diagnostic visit if it is published, and give me five
questions to ask before agreeing to any work. Cite your sources with dates.
```

**Example — before you commit**

```text
Before I book [service or product], tell me:
1. A fair price range in [region], with sources.
2. What to ask before hiring or buying.
3. Common complaints or red flags.
Mark anything you are unsure about.
```

### What AI search does well, and where to be careful

```{tip}
**Where AI search shines:** summarizing options so you do not open ten tabs; explaining what to ask before hiring someone; showing typical price ranges; collecting common complaints from reviews.
```

```{warning}
**Always verify before you commit.**
- **Prices and availability change daily.** Confirm on the provider's own site or by phone.
- **Local details go out of date.** A business may have moved or closed. Call to confirm.
- **Citations can be wrong.** Open at least the source behind any decisive claim.
- **Agents can now act, not just search.** Some assistants can fill in forms or make bookings. In this module, nothing is booked or paid; delegation with approval checkpoints comes in {ref}`module-agents`.
```

### The fact-check habit

AI sounds equally confident whether it is right or wrong. Match your checking to the stakes:

| Stakes | Examples | What to do |
| --- | --- | --- |
| **Low** | A recipe idea, a gift brainstorm | Read it and use your judgment |
| **Medium** | A service you will hire, a plan you share with others | Check the decisive facts at their source |
| **High** | Health, legal, financial or safety decisions | Verify independently with authoritative sources and, where needed, a qualified professional |

Two quick prompts help: *"How confident are you in this, and what sources support it?"* and *"Review your answer and flag any claim that may be outdated or that you are not sure about."* They help you find what to check; they do not replace checking.

### 🛠 Activity D1: Compare three options

*Required · about 25 minutes*

Choose a real decision: three local service providers (a plumber, pest control, lawn care), three products you are considering, or three places for a family outing.

1. Write your criteria and constraints first, in order of importance.
2. Use the research brief to compare the three options with an AI search tool.
3. Build an evidence table: option, each criterion, source, date of the information.
4. Pick the **two claims that decide** your choice (a price, a license, an opening day) and verify each one yourself at its source.
5. Write a two-sentence decision that names any remaining uncertainty.

**Evidence:** the evidence table, your two verified claims (what the AI said, what you found, where), and the decision.

**Accessible path:** a free assistant with web search, or ordinary web search plus a free assistant to organize what you find.

| Claim the AI made | Confirmed / wrong / partly right / could not verify | Source you checked and date |
| --- | --- | --- |
| ...... | ...... | ...... |
| ...... | ...... | ...... |

## Part II — Planning a Family Trip

```{admonition} 🎬 Video — Part II: Planning a Family Trip
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

This activity builds a complete trip plan step by step, like briefing a knowledgeable travel agent over several meetings. The method works for almost any complex plan: a move, a wedding, a home renovation. You will reuse this trip in {ref}`practice-agents`, where an agent does part of the work and you compare.

Run all ten prompts **in one ongoing conversation**, or in your AI workspace, so that the assistant keeps the whole group in mind.

**The scenario:** a three-week family trip through Europe for:

| Traveler | Notes |
| --- | --- |
| Two parents | Comfortable with moderate walking; flexible |
| Sofia, 10 | Loves animals, art and hands-on experiences |
| Lucas, 15 | Into history, street food and photography |
| Two grandparents, 72 and 75 | One uses a walking stick; both tire easily; no long staircases |

Wishes: France, the Netherlands, Germany or Switzerland, and Italy; a mix of rentals and hotels; trains, at least one boat ride and one short flight.

### Phase 1 — Set the stage

**Prompt 1 — Introduce the group**

```text
I need help planning a 3-week family trip through Europe. Before suggesting anything,
here is our group, so you can keep everyone in mind for the whole conversation:
- Two parents, comfortable with moderate walking, flexible with plans
- A girl, 10, who loves animals, art and anything hands-on
- A boy, 15, into history, street food and photography
- Grandparents, 72 and 75; one uses a walking stick; both tire easily;
  we must avoid very long days and long staircases
We want iconic sights and quieter places. Budget: comfortable mid-range.
Do not plan anything yet. Confirm you understand our group and ask me the
3 to 5 most important questions you need answered first.
```

```{tip}
A good assistant asks clarifying questions before planning, like a good human consultant. If it jumps straight to an itinerary, steer it back with Prompt 2.
```

**Prompt 2 — Answer its questions** (adapt to what it asked)

```text
Here are my answers:
- Dates: late June to mid-July
- Flying from: Miami, Florida
- Countries: France, the Netherlands, Switzerland or Germany, and Italy
- Avoid: very crowded tourist traps, extreme heat, stairs without an elevator
- Wishes: one boat ride, one scenic train, and rentals in 2 or 3 places so we can
  stay together and cook sometimes
Now suggest a high-level route: countries and cities only, in an order that makes
geographic sense for our group.
```

### Phase 2 — Build the skeleton

**Prompt 3 — Nights per place**

```text
I like this route. Build a 3-week framework: how many nights in each place.
Consider arrival days, at least one full rest day per week for the grandparents,
and not moving more often than every 2 to 3 days.
Show it as a table: City | Nights | Notes
```

**Prompt 4 — Daily outline**

```text
Turn the framework into a day-by-day outline, one or two bullets per day.
Do not go deep yet. Flag any day that may be too intense for the grandparents.
```

### Phase 3 — Fill in the details

**Prompt 5 — Transport**

```text
Plan how we travel between cities. For each leg, suggest the best transport for
7 people with luggage, considering the grandparents' mobility. We would like
variety: trains, a boat, one short flight, local transit.
Table: From → To | Transport | Approx. duration | Why it works for us
```

**Prompt 6 — Accommodation**

```text
Recommend accommodation for each stop: rental, hotel or a mix, and why.
We need bedrooms for 2 adults, 2 children and 2 grandparents, elevator or
ground-floor access, and a kitchen where we stay 3 or more nights.
Table: City | Type | Key requirements | Neighborhood to target
```

### Phase 4 — Personalize

**Prompt 7 — Something for each child**

```text
For each city, suggest one specific activity for our 10-year-old (animals,
hands-on, art) and one for our 15-year-old (history, street food, photography).
Name real places, not "visit a museum".
```

**Prompt 8 — The grandparents' checklist**

```text
For each city: the one sight worth the effort (confirm it is accessible),
one thing to skip or modify, the best time of day to avoid heat and crowds,
and local transport that makes their day easier.
```

### Phase 5 — Challenge the plan

**Prompt 9 — Devil's advocate**

```text
Play devil's advocate with the whole itinerary:
- Which 2 or 3 days are most likely to exhaust the group?
- What are the top 3 logistical risks?
- What might disappoint a 10-year-old or a 15-year-old?
- Suggest a Plan B for any day that might go wrong.
```

```{tip}
Asking AI to critique its own plan surfaces blind spots that a forward-only conversation misses. The same move works for business plans, essays and big purchases.
```

### Phase 6 — Produce something shareable

**Prompt 10 — The trip companion**

```text
Build a trip companion our family can use on the road: a day-by-day view,
transport and accommodation for each leg, a "who will love this" tag for
each activity, a packing checklist, and a quick-reference card with emergency
numbers and key phrases in each language. Make it easy to read on a phone.
```

Many assistants can now produce this as a shareable page or document rather than plain text.

### Verify before you rely on it

The plan is only as good as its facts. Before calling it done, check the details that would hurt most if wrong:

1. **Opening days and hours** of each planned visit, on the attraction's own site.
2. **Accessibility claims** (elevators, step-free routes) on the official site or by email.
3. **Train and boat times** for at least two legs, on the operator's site.
4. **Prices** for the itemized budget, marked with the date you checked.

### 🛠 Activity D2: Plan a family trip

*Required · about 40 minutes*

Complete the ten prompts with the fictional family above, or adapt them to a real trip of your own. Then verify at least four facts from the list above and add an itemized budget.

**Evidence:** the shareable plan, the itemized budget, and a verification log (claim, source, date, result). Nothing is booked or paid.

**Accessible path:** any free assistant for the ten prompts; ordinary web search for the verification.

| Technique | What it means | Prompt |
| --- | --- | --- |
| **Context-setting** | Describe who is involved and what matters before asking for anything | 1 |
| **Layered building** | Skeleton first, details later | 3 to 6 |
| **Persona targeting** | Ask separately for each person's needs | 7, 8 |
| **Constraints** | Say what to avoid, not only what you want | 2, 3, 6 |
| **Devil's advocate** | Ask AI to critique its own plan | 9 |
| **Artifact request** | Turn the conversation into something usable | 10 |

## Part III — What's for Dinner?

```{admonition} 🎬 Video — Part III: What's for Dinner?
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Modern assistants can **see and speak**. Instead of typing a list of ingredients, you can show them: take a photo of your fridge, or turn on the camera in voice mode and talk through what to cook. This is **multimodal AI** in everyday use.

### How it works

1. Open an assistant that accepts photos or live camera, on your phone or computer. Most major assistants offer this; see the {ref}`landscape-snapshot`.
2. Show it your ingredients, with a photo or the live camera.
3. Ask, by voice or text:

```text
These are the ingredients I have. Suggest two simple dinners I can make in
30 minutes. I am not an expert cook.
```

4. Keep the conversation going: *"I do not have cream; what can I use instead?"*, *"Make it for four people"*, *"Give me the full steps for the second one"*, *"What should I buy to make this three nights this week?"*

Notice what it recognizes in the image, and what it gets wrong. A bag of sugar can look like flour; a sauce bottle may be read as something else. Correct it, and it adjusts.

```{warning}
**Food safety and allergies.** An assistant can suggest ideas and explain steps, but it is not a food-safety authority or a dietitian. It cannot see whether food has spoiled. For storage times and safe temperatures, check an official source such as [FoodSafety.gov](https://www.foodsafety.gov/). For allergies and medical diets, follow your own judgment and professional advice.
```

### 🛠 Activity D3: What's for dinner?

*Recommended · about 20 minutes*

**Materials:** {download}`d3_pantry.md <data/everyday/d3_pantry.md>` (fictional household, pantry and constraints), or a photo of your own kitchen.

1. Give the assistant the pantry and constraints, or show it your kitchen.
2. Ask for five weeknight dinners and a shopping list within the budget.
3. Check every constraint: the peanut allergy, no pork for one adult, 35 minutes, $45.
4. Ask which items may not be safe to use, then check those answers yourself at an official food-safety source.

**Evidence:** the plan and shopping list, with each constraint marked as met or flagged.

**Accessible path:** paste the pantry file into any free assistant.

## Part IV — Household Decisions and Scams

```{admonition} 🎬 Video — Part IV: Household Decisions and Scams
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Organizing a decision

AI is good at organizing a household decision: listing options, laying out costs over time, and preparing the questions you need to ask. It is not a financial adviser, lawyer or doctor, and should not make the decision for you.

```text
I am deciding between [option A] and [option B] for [situation].
Lay out the costs over [period], the main risks of each, and what would change
the answer. Then list the questions I should ask [the provider / an adviser]
before deciding. Do not tell me which to choose.
```

The same approach works before an appointment. Asking AI to help you **prepare questions** for a doctor, a mechanic or a bank officer is a safe and useful use; asking it for a diagnosis or a personal investment decision is not.

### AI-enabled scams

The same technology that helps you also helps scammers. Three changes matter most:

- **Perfect messages.** Scam texts and emails no longer give themselves away with spelling mistakes. AI writes fluent, personalized messages.
- **Cloned voices.** A few seconds of someone's voice, from a video posted online, can be enough to clone it. The Federal Trade Commission warns that in a family-emergency call you should [not trust the voice](https://consumer.ftc.gov/scams/family-emergency-scams), and should instead call your relative on a number you know is theirs.
- **Faked video.** A face on a video call can be generated too.

The defense is the same habit taught throughout this program: **slow down and verify through a channel you already trust.**

| Warning sign | What to do |
| --- | --- |
| Urgency: "within 24 hours", "right now" | Stop. Real organizations give you time. |
| Secrecy: "don't tell anyone" | Tell someone you trust before acting. |
| Unusual payment: gift cards, cryptocurrency, payment apps, wire transfers | Do not pay. No legitimate agency or relative in trouble needs gift cards. |
| A link or number in the message | Do not use it. Go to the official site or call a number you already have. |
| A familiar voice or face asking for money | Hang up and call the person back on their known number. Ask the family safe word. |

You can also ask an assistant to help: *"Here is a message I received. What warning signs do you see, and how could I check it safely?"* Its answer helps you think; it cannot confirm that a message is genuine. Report scams at [ReportFraud.ftc.gov](https://reportfraud.ftc.gov/).

### 🛠 Activity D4: Prepare for an appointment

*Optional · about 20 minutes*

Use AI to prepare a list of questions for a fictional appointment: a doctor's visit about a new prescription, a meeting with a contractor about a roof repair, or a bank meeting about a savings account. Or compare two household budget options with the decision prompt above.

**Evidence:** a question list or a short decision memo. It must contain no diagnosis and no personal investment recommendation.

### 🛠 Activity D5: Scam check

*Required · about 15 minutes*

**Materials:** {download}`d5_scam_scenarios.md <data/everyday/d5_scam_scenarios.md>` (three fictional scenarios).

1. For each scenario, list the warning signs and write what you would do, step by step.
2. Ask an assistant to analyze one scenario. Compare its answer with yours: what did it add, and what would it be unable to confirm?
3. Write your family safe-word plan: who knows it, how you will share it, and what you will do if a caller cannot answer it.

**Evidence:** your three decisions with reasons, and your safe-word plan (do **not** write the word itself in what you submit).

**Accessible path:** this activity needs no AI tool except for step 2, which any free assistant can do.

## Evaluate and use responsibly

- **Verification step:** before acting on any AI-assisted decision, verify the two claims the decision depends on, at their source, and note the date.
- **Responsible-use check:** *What happens if the AI is wrong?* The higher the cost, the more independent checking the decision needs. See the {ref}`responsible-use checklist <responsible-use-checklist>`.

## Knowledge check

1. What can a deep-research tool do that a quick AI search cannot, and what new risk does it bring?
2. Why should you record the date of each piece of information in a comparison?
3. In the trip exercise, what is the purpose of Prompt 9?
4. An assistant looks at a photo of your fridge and says the chicken is "still good". Should you rely on that?
5. A caller sounds exactly like your grandson and asks for money for bail. What is the single most important thing to do?

```{dropdown} Answers
1. It runs many searches and reads many sources to produce a structured, cited report. The risk is that weak sources are treated as strong, or that citations do not say what the report claims, so decisive claims must still be checked.
2. Prices, availability and local details change. A date tells you how current the information was, and when it needs checking again.
3. To make the AI critique its own plan, surfacing risks, exhausting days and disappointments that forward-only planning misses.
4. No. The assistant cannot see whether food is safe; check storage times at an official food-safety source and use your own judgment.
5. Do not trust the voice: hang up and call him, or another family member, on a number you already know. Do not send money, and use your family safe word.
```

## Key takeaways and reflection

- Decide your criteria first; then let AI gather and organize.
- Ask for sources and dates, and verify the claims your decision depends on.
- Build big plans in layers, and ask AI to challenge its own work.
- Multimodal AI makes everyday help faster, but it cannot judge safety for you.
- With scams, slow down and verify through a channel you already trust.

> Think of the last important decision you made. Which part would AI have helped with, and which part should have stayed entirely yours?

## Further reading

- Federal Trade Commission. [Family emergency scams](https://consumer.ftc.gov/scams/family-emergency-scams). Consumer advice.
- U.S. Department of Health and Human Services. [FoodSafety.gov](https://www.foodsafety.gov/).
- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
- Current AI search, deep-research and multimodal tools: {ref}`landscape-snapshot`.
