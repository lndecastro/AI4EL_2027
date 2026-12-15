(module-productivity)=
# Module 5: AI for Productivity

*Last reviewed: December 2026 · Video parts: 4*

Most everyday work is turning information into something useful: a reply to an email, a summary of a long document, a budget, a CV. This module shows you how to do that with AI, and how to check the result before you rely on it. It puts the brief from {ref}`module-prompting` and the workspace from {ref}`module-context` to work on four kinds of everyday tasks.

> **The central idea of this module:** AI is not a magic button. It is a capable assistant that responds to how clearly you brief it, and you remain responsible for everything that leaves your hands.

**Guiding question:** How do I turn everyday information and requests into useful, editable results?

## Learning objectives

By the end of this module, you will be able to:

- Draft, rewrite and summarize emails, and check every name, date and commitment before sending.
- Ask questions of a document and get answers grounded in it, with the passages cited.
- Build a simple spreadsheet with AI, and check that its totals and formulas are correct.
- Tailor a CV and cover letter to a real job without inventing qualifications, and rehearse an interview.
- Turn a tested brief into a reusable skill.

Sample files are listed with each activity. They are fictional, so you do not need to share any personal data to complete the module.

## Part I — Email and Written Communication

```{admonition} 🎬 Video — Part I: Email and Written Communication
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Email is where many people spend a large part of their day, and it is one of the places where AI gives the most immediate value.

### What AI can do with email

| Task | What AI does | When it helps |
| --- | --- | --- |
| **Drafting from scratch** | Writes a complete email from your notes | When you are staring at a blank screen |
| **Rewriting** | Adjusts tone, clarity, length and politeness | When your draft feels off but you cannot say why |
| **Summarizing threads** | Extracts decisions, open questions and next steps | Before you reply to a long chain |
| **Difficult replies** | Helps you answer calmly and constructively | When you are upset and need a measured response |
| **Plain language** | Turns technical or legal wording into everyday words | When you receive something confusing |

### Email briefs

Each template below follows the brief structure from {ref}`module-prompting`: the goal, the audience, the context, the constraints, the format, and what you will check. Copy a template, fill in the brackets, and save the ones that work in your Prompt Library.

**Template 1 — Draft an email from notes**

```text
Goal: write an email to [recipient and their role] so that [what you want to happen].
Context: [one or two sentences of background].
Points to include:
- [point 1]
- [point 2]
- [point 3]
Constraints: do not commit me to any date, amount or decision that is not in my points.
Tone and length: [friendly / formal / direct], no more than [number] sentences.
After the draft, list every name, date and amount you used.
```

**Template 2 — Improve a draft**

```text
Improve the email draft below. Make it more [concise / warm / professional].
Keep the meaning and every fact exactly as they are.
Show me the revised email, then list what you changed and why.

Draft:
[paste your draft]
```

**Template 3 — Reply to a difficult email**

```text
I received the email below and need a calm, professional reply.
My goal is to [acknowledge / apologize / disagree / clarify / decline].
Constraints: [do not mention X / keep it under 120 words / do not promise a deadline].

Email I received:
[paste the email]
```

**Template 4 — Summarize a thread**

```text
Summarize the email thread below in bullet points:
1. The main issue
2. Who is involved and what each person wants
3. Decisions already made
4. Open questions and next steps, with any dates mentioned
If two messages contradict each other, point it out.

Thread:
[paste the thread]
```

```{important}
Always re-read an AI-drafted email before sending it. Look for anything that does not sound like you, any detail the AI may have invented, and any commitment you did not intend to make. AI drafts; you decide and you send.
```

### Email in connected assistants

Many assistants can now connect to your email account. Connected, they can search your inbox, summarize threads and prepare drafts without copying and pasting. Some can also send, schedule or file messages on your behalf, which is a form of delegation covered in {ref}`module-agents`.

For everyday use, start with the safest setup: **read-only access, drafts only, and nothing sent without your review**. Which assistants offer email connections, and on which plans, is listed in the {ref}`landscape-snapshot`.

### 🛠 Activity P1: Reply to a thread

*Required · about 20 minutes*

**Materials:** {download}`p1_email_thread.md <data/everyday/p1_email_thread.md>` (fictional thread about a community garden).

1. Read the thread. Note the budget, the dates and who said what.
2. Use Template 4 to summarize it. Check the summary: did the AI notice that the budget changed from $2,400 to $2,150?
3. Use Template 1 to draft Dana's reply, following the task at the end of the file.
4. Check your draft line by line. Make a short fact-check log: every name, date, amount and commitment in the draft, and where it comes from in the thread.
5. Revise until the log shows no invented or outdated detail.

**Evidence:** your final draft and the fact-check log.

**Accessible path:** any free chat assistant; paste the thread as text.

**Optional, connected path:** if your assistant connects to email, try summarizing a real thread from your own inbox with read-only access. Do not let it send anything.

**Reflect:** Which error would have been most embarrassing if the email had gone out unchecked?

## Part II — Documents and Personal Knowledge

```{admonition} 🎬 Video — Part II: Documents and Personal Knowledge
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Beyond email, AI is very useful with longer documents: reports, articles, meeting notes, policies and contracts.

### What AI can do with documents

**Summarize.** Instead of reading 20 pages to find the three things that matter to you, ask for what you need:

```text
Summarize this document in five bullet points for [your role or situation].
Focus on recommendations and anything I need to act on.
Quote the sentence each bullet comes from.
```

**Answer specific questions.** Asking for the supporting passage makes the answer easy to check:

```text
Using only the attached document, answer these questions.
For each answer, quote the passage it comes from.
If the document does not answer a question, say so instead of guessing.
1. [question]
2. [question]
3. [question]
```

**Turn notes into documents.** Rough notes become a clear summary in seconds. Try it with the deliberately messy {download}`meeting notes <data/everyday/meeting_notes_raw.txt>`:

```text
The attached notes are from a planning meeting. Turn them into a meeting summary
with: attendees, decisions, action items (owner and due date), and open questions.
Mark anything in the notes that is unclear instead of guessing.
```

**Explain difficult language.** Legal, medical and technical writing becomes readable:

```text
Explain the following paragraph in plain, everyday English.
Assume I have no background in [law / medicine / finance].
Then list the two or three things it means for me in practice.

[paste the paragraph]
```

*Example — Legal (lease agreement)*

```text
"Notwithstanding any other provision of this Agreement, Tenant shall indemnify, defend,
and hold harmless Landlord and its respective officers, directors, employees, agents,
successors, and assigns from and against any and all claims, damages, losses, costs, and
expenses, including reasonable attorneys' fees, arising out of or related to Tenant's use
or occupancy of the Premises, any breach or default by Tenant under this Agreement, or any
act or omission of Tenant or Tenant's agents, employees, contractors, or invitees."
```

*Example — Medical (discharge instructions)*

```text
"Patient presents with a diagnosis of moderate non-erosive gastroesophageal reflux disease
(GERD) with associated dysphagia. Treatment protocol includes initiation of a proton pump
inhibitor (PPI) regimen administered once daily prior to the first meal. Patient is advised
to maintain head-of-bed elevation of no less than 30 degrees, avoid consumption of known
lower esophageal sphincter (LES) relaxants including caffeine, alcohol, and high-fat foods,
and to follow up with a board-certified gastroenterologist within four to six weeks."
```

```{warning}
A plain-language explanation of a legal or medical text helps you understand it and prepare questions. It does not replace advice from the lawyer, doctor or pharmacist responsible for your situation.
```

### Source-grounded tools

A **source-grounded** tool answers from the documents you give it, and shows which passage each answer comes from. This is the retrieve-and-generate idea from {ref}`module-context`, packaged for everyday use. Two examples of the category:

- **Notebook tools** (for example Google's Gemini Notebook, formerly NotebookLM) let you collect several sources in one notebook, ask questions across them, and turn them into summaries, study guides, quizzes, mind maps and audio or video overviews.
- **Research-paper tools** (for example SciSpace) are built for academic papers: they explain dense passages, define terms and help you find related studies. Try one with the {download}`systematic review of transfer learning in nature-inspired algorithms <data/everyday/research_paper_TLBIA.pdf>` by Rita Xavier and Leandro de Castro, published open access in *Artificial Intelligence Review*.

Even source-grounded answers can contain statements the source does not support, so check the cited passages. Current tools, features and free-tier limits are listed in the {ref}`landscape-snapshot`.

```{tip}
**Explore a real public document.** The *Dietary Guidelines for Americans, 2025–2030*, published by the U.S. Departments of Agriculture and Health and Human Services in January 2026, are available from the [Office of Disease Prevention and Health Promotion](https://odphp.health.gov/our-work/food-nutrition/current-dietary-guidelines). Load them into a notebook tool and ask what they recommend for a person your age. Then compare one answer with the passage it cites.
```

### 🛠 Activity P2: Question a document

*Required · about 25 minutes*

**Materials:** {download}`p2_sample_report.md <data/everyday/p2_sample_report.md>` (fictional library annual report).

1. Give the report to an assistant, or to a notebook tool if you have one.
2. Ask these questions, requiring a quoted passage for each answer:
   - How many people attended the AI for Everyday Life pilot, and how many were on the waiting list?
   - Which problem could affect future AI sessions at the Central branch?
   - What share of the budget went to technology?
   - How many people use the library's mobile service? *(The report does not say. A good answer says so.)*
3. Ask for a one-page brief for the library board, in plain language, with three recommendations.
4. Check three facts in the brief against the report, and mark any statement that the report does not support.

**Evidence:** the one-page brief, with three checked references and any unsupported statements marked.

**Accessible path:** any free chat assistant; paste the report as text.

**Reflect:** Did the assistant admit when the report did not contain an answer, or did it guess?

## Part III — Spreadsheets and Everyday Numbers

```{admonition} 🎬 Video — Part III: Spreadsheets and Everyday Numbers
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Spreadsheets make many people nervous. AI changes that: you can describe what you want in plain words, and AI builds it, explains it and writes the formulas. Your job shifts from *knowing how* to *checking that it is right*.

### Build a personal finance tracker

A finance tracker is something most people know they should have and few actually do. With AI you can build one in minutes. This one has two tabs:

- **Cash Flow:** money in and out, by category and month.
- **Monthly Summary:** total income, total expenses and the net result for each month, your personal profit-and-loss statement.

```text
Build a personal finance spreadsheet with two tabs.

TAB 1 — CASH FLOW
- Rows are categories (listed below); columns are the 12 months, plus a Total column.
- Add three summary rows at the bottom: Total Income, Total Expenses, Net (income minus expenses).

INCOME: Salary or regular pay; Side income; Other income
HOUSING: Rent or mortgage; Utilities; Internet and phone
FOOD: Groceries; Dining out
TRANSPORTATION: Car payment or insurance; Fuel; Repairs; Transit or rideshare
HEALTH: Insurance; Pharmacy and copays; Fitness
PERSONAL: Clothing and personal care; Subscriptions; Entertainment
SAVINGS AND DEBT: Savings; Credit card payments; Loan payments
OTHER: Gifts and donations; Unexpected

TAB 2 — MONTHLY SUMMARY
- One row per month plus a Full Year row.
- Columns: Month, Total Income, Total Expenses, Net.
- Use formulas that pull from Tab 1; do not type numbers into this tab.
- Green background when Net is positive, red when it is negative.

Use clear headers, bold totals and currency formatting.
Give me the file to download, and list every formula you used in plain language.
```

Many assistants can now create a spreadsheet file for you to download, or work directly in your spreadsheet program. If yours cannot, it will give you a table to paste into a blank spreadsheet. See the {ref}`landscape-snapshot` for current options.

### Fill it in, then check it

To fill in the tracker, you can describe your situation in round numbers, use invented figures, or import transactions. You never need to share real account data.

```text
Fill in my finance tracker with approximate numbers. Use round figures and list
every assumption you make.
1. Monthly take-home income: [amount]
2. Housing (rent or mortgage plus utilities): [amount]
3. Food (groceries plus eating out): [amount]
4. Regular transportation costs: [amount]
5. Debt or loan payments: [amount or "none"]
6. Monthly savings: [amount or "none"]
7. Months that cost more than others: [e.g. "December gifts", "August school supplies"]
```

Then adjust in plain words: *"Change my rent to $1,450 starting in March"*, *"Add a one-time $800 expense in July"*. If you edit the spreadsheet yourself, do not type over cells that contain formulas.

**Checking the numbers** is the part that matters most. AI can make arithmetic mistakes, and a spreadsheet can look right and still be wrong:

1. **Reconcile one total by hand.** Pick one category in one month, add the amounts yourself, and compare.
2. **Test with a changed input.** Change one number, for example double the rent in one month. The monthly total, the net and the summary tab should all change by exactly that amount. If something does not move, a formula is missing.
3. **Ask for the formulas.** Ask the assistant to explain each formula in plain words, and check that the summary tab uses formulas rather than typed numbers.

### Your financial X-ray and dashboard

Once the tracker holds a year of figures, ask for a plain-language summary and charts:

```text
Based on my finance tracker:
1. Write a five-sentence "financial X-ray": my strongest and weakest months,
   whether I am saving, breaking even or overspending, my largest expense category,
   and one thing I might not have noticed.
2. Recommend three charts that would make this data easy to understand, and create them.
3. Show the numbers behind each sentence so I can check them.
```

You can go further and ask the assistant to build an **interactive dashboard**: a small web page with sliders for each income source and expense category, saved scenarios such as "Current", "Job change" or "Rent increase", and live totals and savings rate. Use it to ask "what if" questions, and remember that its numbers are only as good as the tracker behind it.

### What AI can do with any table

| What you need | Example request |
| --- | --- |
| **Understand the data** | "What patterns stand out in this table?" |
| **Write or fix a formula** | "Write a formula that averages column B only where column A says 'Florida', and explain each part." |
| **Summarize in plain words** | "Summarize these figures in two sentences for someone who does not like numbers." |
| **Find problems** | "Flag anything missing, unusually high or low, or inconsistent." |
| **Choose a chart** | "Which chart would show this best, and why?" |

Small tables can be pasted straight into a chat. Larger files can be uploaded in many assistants, including some free tiers. Before sharing any file, remove names, account numbers and other personal details, or replace them with labels such as "Person A".

### 🛠 Activity P3: Finance tracker

*Required · about 35 minutes*

**Materials:** {download}`p3_transactions.csv <data/everyday/p3_transactions.csv>` (three months of fictional transactions for one household).

1. Ask an assistant to build the two-tab tracker using the prompt above, limited to September to November 2026.
2. Give it the transactions file and ask it to fill in the tracker by category and month.
3. Ask for one chart of income versus expenses by month.
4. **Check:** add up the Groceries for October yourself and compare with the tracker. Then change one transaction amount and confirm that every total that should change does change.
5. Ask for a three-sentence financial X-ray of the three months.

**Evidence:** the spreadsheet, the chart, and a note of your manual check and your changed-input test (what you changed, what moved, whether it was correct).

**Accessible path:** paste the CSV into a free chat assistant and ask for the table; paste the table into any free spreadsheet program, then do the checks there.

```{warning}
Use AI to organize and explain your numbers. Before making a financial decision, confirm the figures in the spreadsheet itself, and for important decisions talk to a qualified professional.
```

## Part IV — Career and Professional Presentation

```{admonition} 🎬 Video — Part IV: Career and Professional Presentation
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Your writing, document and data skills come together in career tasks: a professional page, a tailored CV, a cover letter and interview practice. All of them start from a record of your background, such as your CV or a PDF export of your professional networking profile. LinkedIn, for example, lets you save your profile as a PDF from your profile page; menu names change, so check the site's help pages if you cannot find it.

```{important}
**Privacy:** a CV contains personal information. Use your own device, check the assistant's privacy settings first (see {ref}`practice-ethics`), and remove your street address and phone number before uploading. If you prefer, practice with the fictional {download}`profile of Jordan Reyes <data/everyday/p4_sample_profile.md>`.
```

### A personal professional page

A professional page presents you clearly to employers, clients or partners: more personal than a CV, more structured than a social profile.

```text
Using the attached profile, create a one-page professional page for me with:
1. A one-sentence headline
2. A three-sentence summary in the first person, warm and confident
3. Three to five areas of expertise
4. Three or four career highlights
5. Education
6. What I am focused on now
7. Placeholders for contact details

Use only information in my profile. List anything you were unsure about.
```

Read it critically: does it sound like you, and did it misread anything? If you want a web page, ask for an HTML version and preview it before sharing. Publishing it is your decision, and it is optional in this module.

### A tailored CV and cover letter

Generic applications rarely stand out. AI can compare your background with a specific posting and draft documents that connect the two, provided it does not invent anything.

```text
I attached my profile. Below is a job posting.

TASK 1 — TAILORED CV
Sections: Summary, Key Skills, Experience, Education, Certifications.
Highlight what is most relevant to this role and use the posting's wording
where it genuinely matches my experience.
Do not invent or exaggerate anything. Use only what is in my profile.

TASK 2 — COVER LETTER (EMAIL)
A subject line, then three or four short paragraphs, under 300 words:
why I fit, two or three specific connections to the requirements,
and a clear closing. Confident, human, not stiff.

TASK 3 — TRUTH CHECK
List every claim in the CV and letter, and the line of my profile it comes from.
Mark any claim without a source.

Job posting:
[paste the posting]
```

The **truth check** is what makes this safe. Delete or correct every unsourced claim before you use the documents. You are responsible for everything that carries your name.

### Interview practice

AI can play the interviewer, by text or by voice.

```text
Act as an experienced interviewer for the job posting below. I attached my CV.
Ask one question at a time and wait for my answer.
After each answer, tell me one thing I did well and one thing to improve.
Mix background, behavioral and role-specific questions, including at least
two difficult ones. After six questions, summarize my strongest moments and
what to practice.

Job posting:
[paste the posting]
```

Many assistants now offer a **voice mode**, which makes this practice closer to a real interview: you speak your answers and hear the questions. For behavioral questions, use the **STAR** structure: the Situation, your Task, the Action you took, and the Result. Some notebook tools can also turn a job posting and a company's web page into an audio discussion you can join; it is a good warm-up, but less structured than the interviewer prompt above.

```{important}
Interview practice with AI builds confidence; it does not predict what you will be asked. Real interviewers bring context and judgment that AI does not have.
```

### 🛠 Activity P4: CV and interview

*Recommended · about 30 minutes*

**Materials:** {download}`p4_job_posting.md <data/everyday/p4_job_posting.md>` and either your own CV or {download}`p4_sample_profile.md <data/everyday/p4_sample_profile.md>`.

1. Run the CV and cover-letter prompt, including the truth check.
2. Correct or delete every unsourced claim.
3. Practice four interview questions, by text or voice. Revise one weak answer using STAR.

**Evidence:** the revised CV with no unsourced claims, and your notes on the interview feedback.

**Accessible path:** any free chat assistant with the fictional profile, typed answers instead of voice.

## From Prompt Library to Skill

By now you have briefs that work: an email reply, a document summary, a tracker check. Saving them in your Prompt Library (started in {ref}`practice-prompting`) means you never write them from scratch again. The next step is to turn your best one into a **skill**: a saved set of instructions your assistant applies whenever you ask for that task. Skills are explained in {ref}`module-agents`; here you build one.

**Before saving a brief, check it:**

| Criterion | Question |
| --- | --- |
| **Relevance** | Did the result address what I needed? |
| **Completeness** | Did it cover everything I asked for? |
| **Accuracy** | Were the facts, figures and claims correct (checked, not assumed)? |
| **Reproducibility** | Does it work again with different input? |
| **Format** | Did the result come in the form I asked for? |

### 🛠 Activity W2: From prompt to skill

*Required · about 30 minutes*

**Materials:** {download}`skill_template.md <data/everyday/skill_template.md>`.

1. Choose the most useful brief from your Prompt Library.
2. Fill in the skill template: name, purpose, when to use it, inputs, steps, output, rules, what to do when information is missing, checks and tests.
3. Save it in your assistant, as a skill, a custom assistant, project instructions, or a document you paste at the start of a chat.
4. Test it three ways: a normal case, a case with missing information (it should ask, not guess), and a case with a conflicting instruction (it should point out the conflict).
5. Revise the skill once based on the tests.

**Evidence:** the skill text, the three test results and a one-line note on what you changed.

**Accessible path:** a plain document you paste into any free assistant.

## Evaluate and use responsibly

- **Verification step:** before anything leaves your hands, check every name, date, number and commitment against its source, and run one changed-input test on any spreadsheet.
- **Responsible-use check:** *Am I allowed to share this information with this tool?* Ask it before you paste an email, upload a document or attach a CV. See the {ref}`responsible-use checklist <responsible-use-checklist>`.

## Knowledge check

1. An AI-drafted reply mentions a meeting "next Tuesday at 10". The thread never mentioned a time. What should you do?
2. What makes an answer from a document easy to verify?
3. You change one expense in your tracker, but the monthly net does not change. What does that tell you?
4. Why ask for a truth check when tailoring a CV?
5. What is the difference between a prompt in your library and a skill?

```{dropdown} Answers
1. Remove or correct it before sending. The AI invented a commitment; you are responsible for what you send.
2. A quoted passage for each answer, and an explicit "the document does not say" when it does not.
3. A formula is missing or a number was typed over a formula; the tracker is not reliable until it is fixed.
4. AI can blend the job's requirements into your background. Matching each claim to a line of your profile shows what is real and what was invented.
5. A prompt is text you paste each time; a skill is a saved, tested set of instructions the assistant applies whenever the task comes up, including what to do when information is missing.
```

## Key takeaways and reflection

- AI drafts; you decide, check and send.
- Ask for sources, passages and formulas, so that checking is fast.
- A spreadsheet is only right when a changed input changes every total it should.
- Career documents must contain only what is true about you.
- Tested briefs become skills, and skills save time every week.

> Which task from this module will save you the most time in the next month, and what will you always check before relying on it?

## Further reading

- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
- U.S. Department of Agriculture and U.S. Department of Health and Human Services. (2026). [*Dietary Guidelines for Americans, 2025–2030*](https://odphp.health.gov/our-work/food-nutrition/current-dietary-guidelines).
- Xavier, R., and de Castro, L. N. (2026). On the use of transfer learning in nature-inspired algorithms: a systematic review. *Artificial Intelligence Review*, 59, 22. [doi:10.1007/s10462-025-11404-6](https://doi.org/10.1007/s10462-025-11404-6)
- Current assistants, connectors and document tools: {ref}`landscape-snapshot`.
