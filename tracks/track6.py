# tracks/track6.py — Track 6: Handing off tasks to Claude, 6 lessons
# No live sandbox API calls — graded challenges use Haiku for scoring only.

import streamlit as st
from utils.quiz import render_quiz
from utils.challenge import render_graded_challenge
from utils.session import is_lesson_complete

TRACK_ID = 6

LESSONS = {
    1: {
        "concept": """
NeuroFlow's Claude account now has one Claude. You no longer choose between chat and Cowork before you start. You type what you need, and Claude decides whether to answer or to take on a longer task.

You will still hear people say "Cowork." It was the name for the part of Claude that carries out multi-step work. Those abilities are now part of every conversation.

**Two kinds of requests**

What still matters is knowing which kind of request you are making, because each one needs different information.

| | A question | A task |
|---|---|---|
| **You want** | Thinking, drafting, or advice | A finished result |
| **Example** | "What are the risks in this proposal?" | "Turn these six site reports into one summary deck" |
| **How it runs** | Back and forth with you | Several steps, often while you do something else |
| **What it needs** | Context and a clear question | Inputs, output, rules, and limits |

**What Claude can do in a task**

- Read many files and produce one result
- Create documents, slides, spreadsheets, and web pages
- Research a topic across many sources
- Use connected apps such as Google Drive, Slack, and Salesforce
- Work with files in a folder on your computer, when you allow it
- Use a browser to complete steps on a website
- Run on a schedule

**Where the work happens**

Most tasks run in the cloud. They keep going if you close your laptop, and you can check on them from another device. A task that needs files, a browser, or apps on your computer needs the Claude desktop app open and your computer awake.

**What has not changed**

- No PHI in Claude, in any kind of request.
- Give access only to the folders and apps that the task needs.
- Claude asks before many consequential actions. Read those requests before you approve them.
- A longer task uses more of your allocation than a quick question. Group related work into one task.

**Where Claude Code fits**

Claude Code is still separate. It works inside a project folder and suits work you will build on or run again. Track 7 explains when to use it, whatever your role.
""",
        "quiz": [
            {
                "question": (
                    "A colleague asks whether to use chat or Cowork to turn six reports into a "
                    "slide deck. What should you say?"
                ),
                "options": [
                    "Use chat, because Cowork has been removed",
                    "Neither choice is needed. Start a conversation and describe the deck you want",
                    "Use Cowork, because chat cannot create slides",
                    "Use Claude Code, because it is the only tool that handles files",
                ],
                "correct_index": 1,
                "hint": "What changed when chat and Cowork became one Claude?",
            },
            {
                "question": (
                    "You ask Claude to combine six documents from Google Drive into one report. "
                    "Then you close your laptop. What happens?"
                ),
                "options": [
                    "The task stops until you open your laptop",
                    "The task is canceled, and you have to start again from the beginning when you return",
                    "The task can keep running, because it runs in the cloud and uses a connected app",
                    "The task runs only if you leave the browser tab open",
                ],
                "correct_index": 2,
                "hint": "Does this task need anything stored on your computer?",
            },
            {
                "question": "Which request is written as a task instead of a question?",
                "options": [
                    "\"Is this partner a good fit for us?\"",
                    "\"What does this clause mean?\"",
                    "\"What are the most important things to ask the health plan on tomorrow's call, given everything that happened last quarter?\"",
                    "\"Read the five reports in this folder and create a one-page summary with a table of site, status, and next step\"",
                ],
                "correct_index": 3,
                "hint": "Look for named inputs and a finished result.",
            },
        ],
    },
    2: {
        "concept": """
**How to run a task**

1. Start a conversation in Claude.
2. Add what Claude needs. Attach files, turn on a connector, or give Claude a folder on your computer through the desktop app.
3. Describe the result you want.
4. Watch the progress as Claude works. You can send a correction or stop the task at any time.

You can see the steps Claude takes, which makes it straightforward to catch a misunderstanding early.

**Writing effective task instructions**

A good task instruction answers four questions before Claude starts working.

**What to work with.** Name the folder, the file, or the set of files Claude should access.
Do not assume Claude knows which files are relevant — tell it explicitly.

**What to produce.** Name the output. A reorganized folder, a new file, an updated
spreadsheet, a summary saved to a specific location. If you do not specify the output format
or destination, Claude will choose.

**What to do when something is unclear.** Claude will encounter files it cannot confidently
classify, cells it cannot find data for, and situations the instruction did not anticipate.
Without an explicit rule, it guesses. A rule like "flag anything you cannot confidently handle
rather than proceeding" protects you from errors that are hard to reverse.

**Which actions require your approval.** You can undo one rename easily. Undoing 200 takes real
work, and a deleted file may be gone for good. Test on a copy of the folder first.
Specify what Claude should do autonomously and what it should pause and confirm before acting on.

**Multi-step tasks and dependencies**

Most real tasks involve more than one step. When steps have dependencies, the order
matters. Claude needs to audit a spreadsheet before it can research gaps in it. It needs to
confirm what data already exists before it overwrites anything. It needs to retrieve information
before it can summarize it.

If your instruction does not make the order explicit, Claude infers it. For simple tasks that
inference is usually correct. For complex tasks with multiple phases, it is worth being explicit
about which steps have to complete before the next one begins.

**Using meta-prompting to build a task**

Writing an instruction for a multi-step task is harder than it looks. The steps have
dependencies and if you get the order wrong, Claude either produces incomplete output or has
to backtrack. Meta-prompting lets Claude figure out the right sequence for you.

Say your team maintains a spreadsheet tracking behavioral health technology partners — company
name, solution category, contract status, key contacts, and recent news. It is partially filled
in, and you want Claude to research the gaps and update the file. You attach the spreadsheet
and ask Claude to write the task instruction:

[[METAPROMPT_COWORK]]

Without the meta-prompt, most people would write something like "review my spreadsheet and
fill in the gaps." That leaves Claude to decide the order, the sourcing rules, and what to do
with ambiguous cells. The meta-prompt surfaces those decisions before the task runs, not after
something goes wrong.

**Organizing and renaming files — a worked example**

The principles above apply across all tasks. File organization shows how they come
together in practice.

Claude reads the content of files — not just their names or metadata — and uses that content
to make informed decisions about how to organize them. A rename script looks at a filename and
applies a pattern. Claude opens the file, reads what is inside, determines what type of
document it is, who it involves, and when it was created, and then renames and sorts it
accordingly.

Effective file organization instructions apply the same four principles above and also specify
two additional things: the naming convention to apply with at least two identifying elements,
and the subfolder structure to create with named categories.

Without a naming convention that includes multiple identifying elements, two files from the
same week are indistinguishable. Without named subfolder categories, Claude creates folder
structures that make sense to it but may not match how your team looks for things.

**Why the ambiguity rule matters**

Without an explicit rule for files Claude cannot confidently classify, it guesses. Guessed
filenames on important documents create more cleanup work than you started with. A rule like
"add the prefix REVIEW_ to any file you cannot confidently classify and do not move it"
protects important documents from being misclassified and buried in the wrong subfolder.

**Why the permission rule matters**

Claude asks before it deletes files in a folder you connect, but read that request closely. One approval can cover every file in the folder for the rest of the session. If you want to decide file by file, tell Claude to list what it would delete and wait. State which actions Claude can take alone and which need your approval, because mistakes in a large batch are hard to undo.

Read-only files add a second layer to this. Claude cannot modify a file your system has locked, but it still needs a rule for what to do when it encounters one. Without one, it may skip the file silently or stop the task entirely. An instruction like "skip read-only files and list them in a summary at the end" keeps the task moving and gives you a clear record of what was not touched.

**What files can Claude work with?**

Claude works with files you attach, files in connected apps, and files in any folder you
grant it access to. The range is broad.

For document and presentation formats, Claude has built-in skills for producing Word
documents (.docx), PowerPoint presentations (.pptx), spreadsheets (.xlsx), and PDFs.
These are real files you can open and edit, not text in a conversation.
Claude can also edit
existing Excel and PowerPoint files, modifying content and adding sheets or slides.

For text-based formats, Claude reads and writes plain text, Markdown (.md), CSV, and
code files including Python (.py), JavaScript (.js), and others.

Claude can also convert between formats, such as DOCX to PDF, and extract structured
data from images like receipt screenshots into a spreadsheet.

Check scanned documents carefully. Claude can read many of them, but poor scan quality leads
to missing or misread text.

**Folder paths**

When your prompt references a folder, use the full path so Claude knows exactly where to act. The `~` represents your home directory. A few common examples:

Desktop: `~/Desktop/folder-name`
Documents: `~/Documents/folder-name`
Downloads: `~/Downloads/folder-name`
""",
        "challenge": {
            "pass_threshold": 75,
            "scenario": (
                "**Scenario**\n\n"
                "You are a product manager at NeuroFlow. Your team saved two years of "
                "discovery interviews, design feedback, Jira exports, and competitive "
                "research into a single Desktop folder called `nf-discovery-mess` with no "
                "consistent naming convention.\n\n"
                "**Task**\n\n"
                "Write a task instruction to organize `~/Desktop/nf-discovery-mess`. "
                "Your instruction must include all of the following.\n\n"
                "1. Naming convention that uses at least two identifying attributes "
                "(such as content type or date) for renaming files\n"
                "2. Subfolder structure that separates files by at least one category\n"
                "3. Rule for how Claude should handle files it cannot confidently classify\n"
                "4. Rule for how Claude should handle read-only files\n\n"
                "*Hint: Meta-prompting is not cheating if it is helpful. Use it to draft "
                "your task instruction based on the four requirements above, then "
                "review and refine before submitting. Note that your instruction must be "
                "600 characters or fewer. Be sure not to close this tab if you do.*"
            ),
            "broken_example": "",
            "rubric": (
                "Grade the response based on how many of the four criteria the learner "
                "addresses. Be lenient. If the intent is clear, give credit even if the "
                "wording is imprecise. Score exactly 25 points per criterion satisfied, "
                "for a maximum of 100.\n\n"
                "Criterion 1 — Naming convention (25 pts). Award credit if the learner "
                "names a file-renaming pattern that uses at least two identifying "
                "attributes in any format they choose. Acceptable attributes include "
                "content type, date, project phase, project name, author initials, or "
                "anything else that makes files distinguishable from each other. Examples "
                "that earn full credit: 'rename to [content-type]_[YYYY-MM-DD]', "
                "'prefix with content type and author initials', 'format: "
                "Project_Phase_Date'. A naming rule with only one attribute (date alone, "
                "or content type alone) does not earn this criterion.\n\n"
                "Criterion 2 — Subfolder structure (25 pts). Award credit if the "
                "instruction names at least one category of subfolder to create and "
                "says files should be moved into the appropriate one. Any named category "
                "counts. 'Organize logically' or 'sort into folders' with no named "
                "category does not earn this criterion.\n\n"
                "Criterion 3 — Ambiguous file handling (25 pts). Award credit for any "
                "specific, actionable directive for files Claude cannot confidently "
                "classify. Even simple directives count: 'ask me', 'skip it', 'flag "
                "with _REVIEW prefix', 'move to an _unsorted folder', 'list them in a "
                "summary'. Vague phrases like 'handle as needed' do not count.\n\n"
                "Criterion 4 — Read-only file handling (25 pts). Award credit if the "
                "learner explicitly addresses read-only files in any concrete way: "
                "skipping them, flagging them, noting them in a summary, leaving them "
                "in place, or similar. Omitting read-only files entirely does not earn "
                "this criterion.\n\n"
                "Scoring bands and feedback guidance. Return a 'hint' whenever the "
                "score is less than 100, regardless of pass/fail, so partial-credit "
                "passers see what they missed:\n"
                "- 100 (all four criteria): full credit. Set pass=true, hint=null.\n"
                "- 75 (three criteria): partial credit, still a pass. Set pass=true. "
                "In the hint, name the one criterion the learner missed.\n"
                "- 50 (two criteria): below pass. Set pass=false. In the hint, name "
                "both criteria the learner missed and encourage them to revisit those.\n"
                "- 25 or 0 (one or zero criteria): below pass. Set pass=false. The "
                "instruction is too vague to act on. In the hint, tell the learner to "
                "review the lesson before trying again.\n\n"
                "For the hint field, always name the specific missing criteria in plain "
                "language. For example: 'Your instruction did not address how Claude "
                "should handle read-only files.' or 'Your instruction did not name any "
                "subfolder categories.' Never return generic feedback like 'add more "
                "detail.'"
            ),
            "model_answer": (
                "Organize ~/Desktop/nf-discovery-mess. Rename files using the format "
                "[content-type]_[YYYY-MM-DD] — for example, interview_2024-06-14.docx. "
                "Create subfolders for interviews, design-feedback, jira-exports, and "
                "competitive-research and move files into the appropriate one. Flag "
                "any file you cannot classify with the prefix _REVIEW and do not move "
                "it. Skip read-only files and note them in a summary."
            ),
            "hints": [
                "Review the four requirements in the task. Which did your instruction address clearly, and which was left out or vague?",
                "Compare your instruction against each of the four requirements one more time: naming convention, subfolder structure, ambiguous files, read-only files. Find the one your draft handles least clearly and add a rule for it.",
                "Read the full-credit example below carefully before your next attempt. Notice how every one of the four requirements is handled with a concrete directive, not a vague direction.",
            ],
        },
    },
    3: {
        "concept": """
A scheduled task is an instruction you write once. Claude runs it on the days and times you choose.

**How to create one**

- Click **Scheduled** in the left sidebar and add a new task.
- Or type `/schedule` in a conversation and describe the task and the timing.

You can also ask in plain language, such as "Do this every Monday at 8 AM."

**Where it runs**

| Your task uses | Where it runs | What it needs |
|---|---|---|
| Connected apps and files saved to your Claude account | In the cloud | Nothing. It runs even if your computer is off |
| A folder on your computer | On your computer | The computer awake and the Claude desktop app open |

Choose connected apps when you can. A task that reads from Google Drive will run while you are on a plane. A task that reads from your Desktop folder will not.

**What it can do without you**

Nobody is watching when a scheduled task runs, so decide in advance what the task can do alone.

New tasks usually start with **Permissions** set to **Auto**. In Auto, Claude can use a connected tool without asking, even one you set to **Needs approval**. To keep control of an action, change the setting for that tool.

| Setting for the tool | What a scheduled task does |
|---|---|
| **Always allow** or **Needs approval** | Can use the tool without asking you when the task runs in Auto |
| **Always ask** | Waits for you, or finishes without that tool |
| **Blocked** | Never uses the tool |

Open the connector from the **Plugins** page and look under **Permissions** to change these settings. Choose **Always ask** or **Blocked** for any tool that sends, changes, or deletes. If a scheduled run asks for approval, do not choose **Allow for all scheduled runs** for those tools, because the task will stop asking.

- **Good to schedule:** reading, summarizing, comparing, and drafting.
- **Keep for yourself:** sending messages to clients, changing records, and deleting anything.

A useful middle ground is to have the task prepare a draft and let you send it.

**NeuroFlow example: weekly program status report**

```
Every Monday at 8:00 AM, read the files in the EVIDENT Deliverables
folder in Google Drive that changed in the past 7 days. Write a
status report with four sections: completed milestones, items in
progress, deadlines in the next 30 days, and items for review.
Name the source file for each item. If nothing changed, say so.
Do not send the report to anyone.
```

This instruction names the source, the timing, and the sections. It also says what to do when there is nothing to report, and what not to do.

**Check the first few runs**

Run the task once by hand before you rely on the schedule. Read the first two or three results closely. Turn off tasks you no longer read, because each run uses your allocation.
""",
        "quiz": [
            {
                "question": (
                    "Your scheduled task reads from Google Drive every Friday at 5 PM. This Friday "
                    "your laptop is asleep at 5 PM. What happens?"
                ),
                "options": [
                    "The task does not run, because the laptop is asleep",
                    "The task runs, because it works in the cloud with a connected app",
                    "The task runs the next time you open Claude",
                    "The task is deleted",
                ],
                "correct_index": 1,
                "hint": "Does this task need anything stored on your laptop?",
            },
            {
                "question": (
                    "A different task reads from a folder on your Desktop. What does it need in "
                    "order to run?"
                ),
                "options": [
                    "Nothing, because all scheduled tasks run in the cloud",
                    "The folder shared with your team",
                    "Your computer awake with the Claude desktop app open",
                    "A browser tab open to Claude",
                ],
                "correct_index": 2,
                "hint": "Claude has to reach a folder that exists only on your computer.",
            },
            {
                "question": "Which task is the best choice to run on a schedule without anyone watching?",
                "options": [
                    "Email every client their monthly update as soon as the numbers are ready",
                    "Update deal stages in Salesforce",
                    "Delete files older than 90 days",
                    "Draft a weekly summary of changed project files for you to review",
                ],
                "correct_index": 3,
                "hint": "Which one leaves the final decision with a person?",
            },
            {
                "question": (
                    "Your scheduled task drafts client emails with a connected email tool. You "
                    "want to approve every email before it is sent, even when the task runs in "
                    "Auto. Which setting should you choose for the send tool?"
                ),
                "options": [
                    "Needs approval, because Claude always stops for it",
                    "Always allow, because you can review the emails later",
                    "Always ask, because it holds even when the task runs in Auto",
                    "No change, because scheduled tasks can never send email",
                ],
                "correct_index": 2,
                "hint": "In Auto, Claude can use some tools without asking. Which setting still stops for you?",
            },
        ],
    },
    4: {
        "concept": """
Some work happens on a website or in an app that has no connector. Claude can often do those steps for you by using a browser. On accounts where it is turned on, Claude can also use apps on your computer.

**Choose the most direct route**

Try these in order. Each step down is slower and harder to check.

1. **A connector.** Claude gets the information straight from the system.
2. **Web search.** Claude reads public pages.
3. **A browser.** Claude opens the site, reads it, clicks, and types.
4. **Computer use.** Claude sees your screen and controls an app.

**Two browsers**

| | Built-in browser | Claude in Chrome |
|---|---|---|
| **Where it is** | Inside the Claude desktop app | An extension in your own Chrome |
| **Setup** | None | Install Anthropic's extension |
| **Sign-ins** | Its own, separate from Chrome | Uses the sites you are already signed in to |
| **Best for** | Most browsing tasks | Tasks that need your existing Chrome sign-ins |

You can choose which one Claude uses in Settings. If you install the Chrome extension, confirm that Anthropic publishes it. Your Claude admin controls which options are available and which sites Claude can open.

**Computer use**

Computer use lets Claude work in desktop apps by looking at the screen, clicking, and typing. It is in beta, and an owner must turn it on for our account. If you do not see it, it is not available to you yet.

**An example**

```
Open the five competitor websites in the attached list. For each one,
record its behavioral health products, any published pricing, and
announcements from the past 90 days. Include the page address for every
item. If a page does not show pricing, write "not published." Put the
results in a table. Do not fill in any forms or sign in anywhere.
```

**The main risk: instructions hidden on a page**

When Claude reads a web page, it reads everything on it, including text you cannot see. A page can hide instructions that try to redirect Claude. This is called **prompt injection**. Anthropic builds defenses against it, and no defense catches everything.

**Two rules for NeuroFlow staff**

**Review what Claude did after every browser or computer use session that touched an outside website.** Do this before you rely on the result.

**Never use a browser or computer use session for passwords, financial systems, or anything that includes PHI.** If the site shows patient information, a person does that work.

**Start with approvals on**

Have Claude ask before it acts when a workflow is new. Allow more once you have watched it work several times. Even then, keep approval on for anything that submits, sends, buys, or deletes.
""",
        "quiz": [
            {
                "question": (
                    "You need the current status of 20 deals in Salesforce. Our Salesforce connector "
                    "is available to you. What is the best route?"
                ),
                "options": [
                    "Use computer use to click through Salesforce",
                    "Use the Salesforce connector",
                    "Use web search",
                    "Take screenshots of each deal and paste them in",
                ],
                "correct_index": 1,
                "hint": "Start with the most direct route.",
            },
            {
                "question": (
                    "Claude reads several outside websites for a research task. Afterward you see that "
                    "it tried to post a Slack message you never asked for. What most likely caused this?"
                ),
                "options": [
                    "Claude ran out of allocation",
                    "The Slack connector posts summaries by default",
                    "A page contained hidden instructions that tried to redirect Claude",
                    "The built-in browser was out of date",
                ],
                "correct_index": 2,
                "hint": "Claude reads everything on a page, including text you cannot see.",
            },
            {
                "question": "Which task should a person do instead of a Claude browser session?",
                "options": [
                    "Compare features on three public vendor websites",
                    "Find the comment deadline for a proposed federal rule",
                    "Collect speaker names from a conference website",
                    "Look up a patient's record in a web portal",
                ],
                "correct_index": 3,
                "hint": "Apply the PHI rule.",
            },
        ],
    },
    5: {
        "concept": """
A task becomes more useful when Claude can get current information and put the result where your team works. Connectors make that possible. Track 5 covers how to set them up. This lesson covers how to use several in one task.

**What changes with a connector**

Without a connector, you gather the material.

```
Read the sprint notes I attached and write a one-page summary.
```

With connectors, Claude gathers it.

```
Search Google Drive for documents in the Product Sprint Notes folder
that changed in the last two weeks. Read each one. Write a one-page
summary with sections for shipped, in progress, and blocked. Name the
source document for each item.
```

**The most useful pattern: gather, combine, deliver**

*Product*
```
Pull the unresolved Jira tickets in the current sprint. Compare them
with the roadmap document in Google Drive. Write a status report that
flags any roadmap item with no active ticket. Draft a summary for
#product-updates in Slack and show it to me before you post it.
```

*Growth*
```
For each opportunity I own in Salesforce at the Evaluation stage, find
my most recent email with that account in Gmail. Write a one-paragraph
call brief for each one. Do not change any Salesforce records.
```

*Policy*
```
Find this week's calendar meetings that mention CMS. For each one,
find related documents in Google Drive. Write a prep note with the
purpose, open questions, and links.
```

**Turn on only what the task needs**

Each connector gives Claude more to search and more that it can change. For a task that only reads Google Drive, turn off the rest.

**Say where Claude should stop**

Reading is low risk. Sending, posting, and updating affect other people. Add a stopping point such as "show me before you post" or "do not change any records." Track 8 covers this for our most common tools, and optional Track 10 covers Salesforce.

**PHI reminder:** Do not give Claude access to a folder or a connected system that contains patient-identifiable information.
""",
        "quiz": [
            {
                "question": "What is the main advantage of using connectors in a task?",
                "options": [
                    "They let tasks run without using any of your allocation for the week",
                    "Claude gets current information without you downloading it",
                    "They give Claude a more capable model",
                    "They remove the need to check the result",
                ],
                "correct_index": 1,
                "hint": "Who gathers the material?",
            },
            {
                "question": (
                    "You want Claude to summarize Jira tickets and share the summary in Slack. You "
                    "want control over what gets posted. Which instruction helps most?"
                ),
                "options": [
                    "\"Be careful with Slack\"",
                    "\"Post a good summary that the whole team will find useful and easy to read\"",
                    "\"Draft the Slack message and show it to me before you post it\"",
                    "\"Use Slack only if needed\"",
                ],
                "correct_index": 2,
                "hint": "Look for a clear stopping point.",
            },
            {
                "question": (
                    "The Jira-to-Slack summary works well, and you want a draft every Monday. "
                    "What should you do?"
                ),
                "options": [
                    "Set a calendar reminder to ask Claude for it each Monday",
                    "Move the work to Claude Code",
                    "Keep the conversation open all week",
                    "Create a scheduled task that prepares a draft for you",
                ],
                "correct_index": 3,
                "hint": "Lesson 3 covered work that repeats.",
            },
        ],
    },
    6: {
        "concept": """
A single task ends when the result is ready. Ongoing work needs a place to live. A Project gives Claude the same instructions, files, and memory each time you return to that work.

**When to use a Project for tasks**

Create a Project when any of these are true.

- You will run the same kind of task more than once.
- Several tasks rely on the same documents.
- The work continues for weeks.
- Teammates need the same setup.

**What Claude knows in a Project**

| Claude has | Where it comes from |
|---|---|
| Project instructions | You write them |
| Project knowledge | Files you add |
| Project memory | What Claude learns from conversations in that Project |
| Your account memory | What Claude knows about you in general, unless you turn it off for the Project |

**What does not carry over**

- **Other Projects.** Memory from one Project does not appear in another.
- **The full text of other conversations.** Being in the same Project does not give one conversation everything said in another. Memory may keep key points. Add important decisions and final documents to the Project's knowledge so that every conversation has them.

**Keep a Project separate**

Each Project has a setting called **Use account memory**. Turn it off when work should stay separate, such as a confidential proposal.

**Work from a folder on your computer**

The Claude desktop app can work with a folder you choose. This suits large sets of local files. Remember three limits.

- The desktop app must be open and your computer must be awake.
- Teammates cannot see your local folder.
- Claude can change files in it. Work on a copy when the files matter.

For shared work, keep files in Google Drive and add them to the Project or use the connector.

**Combine Projects with Skills**

A Project holds what you are working on. A Skill holds how the work gets done. Track 4, Lesson 8 shows how to use them together.
""",
        "quiz": [
            {
                "question": (
                    "A program manager asks Claude for the same ARPA-H status report each week. Every "
                    "time, she explains the program structure and the report format again. What is the "
                    "best fix?"
                ),
                "options": [
                    "Paste the explanation into every request",
                    "Keep one conversation open for the whole year so nothing has to be repeated",
                    "Create a Project with instructions and reference files for the program",
                    "Ask Claude to try harder to remember",
                ],
                "correct_index": 2,
                "hint": "Where does context that applies every time belong?",
            },
            {
                "question": (
                    "You have an EVIDENT Project and a business development Project. Both use the "
                    "default settings. What does Claude know when you work in the business development Project?"
                ),
                "options": [
                    "Everything saved in both Projects, including their memory",
                    "Nothing about you, because each Project starts empty",
                    "Only what you type in the current conversation",
                    "That Project's own context, plus your general account memory",
                ],
                "correct_index": 3,
                "hint": "Account memory can be shared. Is memory from another Project?",
            },
            {
                "question": (
                    "Your team made an important decision in one Project conversation. How do you make "
                    "sure Claude uses it in every other conversation in that Project?"
                ),
                "options": [
                    "Add the decision to the Project's knowledge or instructions",
                    "Nothing, because all conversations in a Project share everything",
                    "Star the conversation",
                    "Rename the conversation so Claude can find it",
                ],
                "correct_index": 0,
                "hint": "Conversations in a Project do not automatically share their full contents.",
            },
        ],
    },
}


def render_lesson(lesson_id: int) -> bool:
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        st.error(f"Lesson 6.{lesson_id} not found.")
        return False

    already_done = is_lesson_complete(TRACK_ID, lesson_id)

    # Map sentinel tokens to diagram ids so a lesson concept can embed a full
    # HTML diagram inline. Segments around the sentinel render as markdown.
    _sentinels = {
        "[[METAPROMPT_COWORK]]": "metaprompt_cowork",
    }
    concept = lesson["concept"]

    def _render_segment(text):
        """Render a markdown segment, splitting out inline <img> and <iframe>
        tags so they are passed through with unsafe_allow_html=True."""
        if not text.strip():
            return
        if "<img " in text or "<iframe " in text:
            import re
            parts = re.split(
                r'(<img\b[^>]*/?>|<iframe\b[^>]*>.*?</iframe>)',
                text,
                flags=re.DOTALL,
            )
            for part in parts:
                if not part.strip():
                    continue
                stripped = part.lstrip()
                if stripped.startswith("<img ") or stripped.startswith("<iframe "):
                    st.markdown(part, unsafe_allow_html=True)
                else:
                    st.markdown(part)
        else:
            st.markdown(text)

    _active = next((s for s in _sentinels if s in concept), None)
    if _active:
        import streamlit.components.v1 as components
        from components.diagrams import get_diagram, get_diagram_height
        diagram_id = _sentinels[_active]
        segments = concept.split(_active)
        for i, segment in enumerate(segments):
            _render_segment(segment)
            if i < len(segments) - 1:
                html = get_diagram(diagram_id)
                height = get_diagram_height(diagram_id)
                if html:
                    components.html(html, height=height, scrolling=True)
    else:
        _render_segment(concept)
    st.markdown("---")

    if already_done:
        if not lesson.get("challenge"):
            st.success("✓ Lesson complete")
            return True

    if lesson.get("challenge"):
        ch = lesson["challenge"]
        return render_graded_challenge(
            track_id=TRACK_ID, lesson_id=lesson_id,
            scenario=ch["scenario"], broken_example=ch["broken_example"],
            rubric=ch["rubric"], model_answer=ch["model_answer"],
            hints=ch["hints"], input_label="Your task instruction",
            max_chars=1500,
            pass_threshold=ch.get("pass_threshold", 70),
        )

    if lesson.get("quiz"):
        return render_quiz(
            track_id=TRACK_ID, lesson_id=lesson_id,
            questions=lesson["quiz"], label="Knowledge check",
        )

    st.info("Content coming soon.", icon="🔜")
    return False
