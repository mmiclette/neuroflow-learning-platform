# tracks/track7.py — Track 7: Claude Code for every team, 5 lessons
# Written for all staff. Engineering practice lives in Track 9.

import streamlit as st
from utils.quiz import render_quiz
from utils.challenge import render_graded_challenge
from utils.session import is_lesson_complete

TRACK_ID = 7

LESSONS = {
    1: {
        "concept": """
Claude Code works inside a folder. You point it at the folder, describe the result you want, and Claude reads the files, writes whatever code the job needs, runs that code, and saves the result. You review what changed.

The name suggests a tool for engineers. The code is the method, though, and often it is not the product. A policy analyst who asks Claude Code to compare two versions of a rule wants the comparison. Claude may write a short script to produce it. The analyst never has to read that script to check whether the comparison is right.

**Why a script beats a long conversation for some work**

When you ask Claude to read 60 files in a conversation, Claude reads and summarizes each one, and small inconsistencies creep in. When Claude writes a script to process 60 files, the script applies the same rule to every file. You can run it again next month and get the same treatment.

That gives you three things a conversation does not.

- **Consistency.** The same rule applies to file 1 and file 60.
- **Repeatability.** Next month's run takes one sentence.
- **A record.** The folder holds the inputs, the script, and the output, so a colleague can see how you got the answer.

**When to use Claude and when to use Claude Code**

Claude can already work with files, run code, and build pages in a regular conversation. Start there. Move to Claude Code when the work has outgrown a conversation.

| Stay in Claude | Move to Claude Code |
|---|---|
| You need one document, analysis, or answer | You need something you will run again |
| A few files, attached or in a connected app | A folder of many files that belong together |
| The conversation is the workspace | The folder is the workspace, and work continues over days |
| The result is text, a deck, or a sheet | The result is a small tool, dashboard, prototype, or script |

**What stays the same**

The data policy does not change. No Protected Health Information goes into Claude Code, including inside files that happen to sit in the folder you open. Check the folder before you point Claude at it.

You also still own the output. Claude Code can produce a confident, well-formatted, wrong answer. Lesson 5 covers how to check work you did not write.
""",
        "quiz": [
            {
                "question": (
                    "A policy analyst uses Claude Code to compare 40 state bill texts against a "
                    "checklist. Claude writes a script to do it. What does the analyst need to review?"
                ),
                "options": [
                    "Every line of the script, because she is responsible for the code",
                    "The comparison itself, by checking a sample of bills against the source text",
                    "Nothing, because a script cannot make mistakes",
                    "Only the script's file name and location",
                ],
                "correct_index": 1,
                "hint": "The script is the method. What is the product she will rely on?",
            },
            {
                "question": "Which task is the best reason to move from a Claude conversation to Claude Code?",
                "options": [
                    "Drafting a 200-word email to a health plan partner that needs to sound friendly and direct",
                    "Summarizing one attached PDF",
                    "Combining a folder of monthly exports into one report that you will rebuild every month",
                    "Asking what a CMS acronym means",
                ],
                "correct_index": 2,
                "hint": "Look for many files plus a job you will repeat.",
            },
            {
                "question": (
                    "A client success manager wants to open a folder of site reports in Claude Code. "
                    "She thinks one spreadsheet may include patient names. What should she do?"
                ),
                "options": [
                    "Open the folder and tell Claude to ignore patient names",
                    "Open the folder, because Claude Code runs on her own computer",
                    "Rename the spreadsheet so Claude skips it",
                    "Remove that file from the folder and confirm no PHI remains before opening it",
                ],
                "correct_index": 3,
                "hint": "An instruction to ignore data does not keep the data out.",
            },
        ],
    },
    2: {
        "concept": """
Anthropic has published how its own teams use Claude Code, and several of those teams do not write software for a living. Its legal team prototyped a "phone tree" that routes colleagues to the right lawyer. Its growth marketing team built a workflow that reads a spreadsheet of ads, flags the weak performers, and drafts replacements that fit the character limits.

<div style="background:#F0F0F2;border-left:3px solid #757575;border-radius:4px;padding:10px 14px;margin:12px 0;font-size:12.5px;color:#3D3D3D;line-height:1.55;"><span style="font-weight:600;color:#212121;">Source.</span> Anthropic, How Anthropic teams use Claude Code, July 2025. claude.com/blog/how-anthropic-teams-use-claude-code</div>

The same four patterns fit work at NeuroFlow. The examples below are ideas to try, and none of them requires patient data.

**Pattern 1. Process a folder**

You have many files and one rule to apply to all of them.

- **Policy:** Pull the bill number, sponsor, status, and behavioral health provisions from a folder of bill texts into one tracker.
- **Clinical content:** Check the reading level of every article in a content library and list the ones above the target.
- **Marketing:** Combine attendee lists from several conferences, standardize the columns, and remove duplicates.

**Pattern 2. Build a small tool**

You keep doing the same calculation or lookup by hand.

- **Growth:** A savings calculator that a team member can adjust live during a health plan call.
- **Finance:** A page that compares two budget versions and highlights every line that moved.
- **People Ops:** A searchable page of internal policies, built from the documents you already have.

**Pattern 3. Prototype an idea**

You want people to react to something real instead of a description.

- **Product:** A clickable version of a new screen, filled with made-up data, to test before engineering commits time.
- **Clinical:** A walkthrough of a proposed assessment workflow, so reviewers can follow each branch.

**Pattern 4. Understand something technical**

You need an answer that lives in files you cannot easily read.

- **Client success:** Ask how a configuration file is set up and what each setting does.
- **Product:** Ask where a feature lives in a codebase you have access to and what would be affected by a change.

The platform you are using now is an example of Pattern 2. It is a small Python app in a single folder.

**Where to stop**

A prototype is not a product. Before other people depend on something you built, bring it to engineering and the Head of Information Security. That applies to anything shared outside your team, connected to a NeuroFlow system, or shown to a client. A prototype that proves the idea is still valuable, because it gives engineering a working example instead of a written request.
""",
        "quiz": [
            {
                "question": (
                    "A product manager wants feedback on a new referral screen before engineering "
                    "starts. Which use of Claude Code fits best?"
                ),
                "options": [
                    "Build a clickable prototype with made-up data and collect reactions",
                    "Edit the production application directly so users can try it",
                    "Load real patient referrals into a prototype to make it realistic",
                    "Wait, because only engineers should use Claude Code",
                ],
                "correct_index": 0,
                "hint": "The goal is reactions to something real, without real data or production risk.",
            },
            {
                "question": (
                    "A marketing manager has six attendee lists with different column names. She "
                    "needs one clean list and will get more lists next quarter. Why is Claude Code "
                    "a good fit?"
                ),
                "options": [
                    "It has access to attendee data from past conferences that Claude does not have",
                    "It guarantees that the output has no errors",
                    "It can write a script that applies the same cleanup rules every quarter",
                    "It removes the need to check for duplicates",
                ],
                "correct_index": 2,
                "hint": "Think about consistency and repeatability.",
            },
            {
                "question": (
                    "You built a savings calculator that your team likes. A colleague wants to send "
                    "it to a health plan client. What comes first?"
                ),
                "options": [
                    "Send it, because it contains no PHI",
                    "Bring it to engineering and the Head of Information Security",
                    "Ask Claude Code to confirm that it is ready for clients",
                    "Add a disclaimer and send it",
                ],
                "correct_index": 1,
                "hint": "What changes when people outside your team depend on something you built?",
            },
        ],
    },
    3: {
        "concept": """
You can use Claude Code without a terminal. The Claude desktop app includes it, and your Claude Teams seat covers it.

**Open your first session**

1. Install the Claude desktop app and sign in with your NeuroFlow account.
2. Click the **Code** tab at the top of the sidebar.
3. In the row under the prompt box, choose **Local**, then choose the folder you want to work in.
4. Set the permission mode to **Manual** or **Plan** while you are learning.
5. Describe what you want.

Screens change often. If a label differs from this lesson, look for the closest match in the same area.

**Start with a copy**

Make a new folder and copy your files into it. Point Claude Code at the copy. Your originals stay safe while you learn how Claude behaves, and you can delete the folder and start over at any time.

**Choose how much Claude can do alone**

| Mode | What Claude does | Use it when |
|---|---|---|
| **Plan** | Reads files and proposes an approach before starting the work | You are unsure of the approach |
| **Manual** | Asks before it edits a file or runs a command | You are new, or the files matter |
| **Accept edits** | Edits, moves, and deletes files in the folder without asking | You trust the task and can review afterward |
| **Auto** | A background check reviews actions and blocks risky ones | You have done this task before and watched it work |

**Check the mode before your first message.** Claude Code can start in Auto, which does most work without asking you.

**What you will see**

In Manual mode, Claude shows each proposed change before making it. Added lines and removed lines appear side by side or marked in color. This view is called a **diff**. You approve or decline each one.

You will also see requests to run commands. You do not need to know the command language. Ask Claude, "What does this command do, and could it change or delete anything outside this folder?" Decline if the answer does not satisfy you.

**A good first task**

Ask for something that only reads.

```
Look through this folder and tell me what is in it. Group the files
by type and topic. Do not change, move, or create any files.
```

You will learn how Claude explores a folder with little risk to your files. Reading still shares the contents with Claude, so confirm that the folder has no PHI first.

**When something goes wrong**

Click stop. Type a correction. If the session has gone badly off track, start a new one with a clearer request. Starting over is normal and usually faster than repairing a confused session.
""",
        "quiz": [
            {
                "question": "A clinical content manager has never used a terminal. How can she start using Claude Code?",
                "options": [
                    "She needs to learn basic terminal commands first, because Claude Code depends on them",
                    "She can open the Code tab in the Claude desktop app and choose a folder",
                    "She needs a separate license from engineering",
                    "She needs to install Node.js",
                ],
                "correct_index": 1,
                "hint": "The desktop app already includes it.",
            },
            {
                "question": (
                    "You are about to run your first task on a folder of partner documents you cannot "
                    "easily replace. Which setup is safest?"
                ),
                "options": [
                    "Original folder in Auto mode",
                    "Original folder in Accept edits mode, reviewing at the end",
                    "A copy of the folder in Manual mode",
                    "A copy of the folder with no instructions, to see what Claude does",
                ],
                "correct_index": 2,
                "hint": "Protect the originals and approve each step.",
            },
            {
                "question": "Claude asks permission to run a command you do not understand. What should you do?",
                "options": [
                    "Approve it, because Claude would not suggest anything that could cause harm",
                    "Switch to Auto mode so it stops asking",
                    "Close the app and stop using Claude Code",
                    "Ask what it does and whether it could affect files outside the folder",
                ],
                "correct_index": 3,
                "hint": "You can ask before you approve.",
            },
        ],
    },
    4: {
        "concept": """
Each Claude Code session starts without the full conversation from the last one. A file named **CLAUDE.md** carries the important context forward. It sits in your project folder, and Claude reads it at the start of every session.

Think of it as Project instructions for a folder. Track 4 taught you to write those. The same skill applies here.

**What to put in it**

- **Purpose.** What this folder is for and who uses the result.
- **What is here.** Which files are inputs, which are outputs, and which are reference only.
- **Rules.** What Claude should never change, and how to handle anything unclear.
- **Definitions.** Terms that Claude could misread.
- **Checks.** What Claude should confirm before it says the work is finished.

**An example from a policy team**

```
# State behavioral health bill tracker

Tracks state bills that affect behavioral health technology vendors.
The policy team reviews the tracker every Monday.

## Files
- bills/        Bill text as downloaded. Never edit these files.
- tracker.csv   One row per bill. This is the output.
- topics.md     The topics we track and what each one means.

## Rules
- Use only the bill text in bills/. Do not add facts from memory.
- Quote the section number for every provision you record.
- If a provision could fit two topics, put REVIEW in the topic column.

## Before you finish
- Confirm that every file in bills/ has a row in tracker.csv.
- List any bill you could not read.
```

Every line tells Claude something it can act on. Compare that with "be accurate" or "be careful," which give Claude nothing to do differently.

**You do not have to write it from scratch**

Type `/init` in a session and Claude drafts a CLAUDE.md from what it finds in the folder. You can also ask Claude at the end of a good session.

```
Review what we did in this session. Update CLAUDE.md so that the next
session follows the same rules without me repeating them.
```

Then read the draft and correct it. Claude can see your files. It cannot see your team's decisions.

**Skills work here too**

A Skill you use in Claude can also work in Claude Code. CLAUDE.md describes this folder. A Skill describes a method you use in many folders. Track 4, Lesson 8 covers that distinction in depth.
""",
        "quiz": [
            {
                "question": "What problem does CLAUDE.md solve?",
                "options": [
                    "It makes Claude Code run faster",
                    "It gives every new session the same context and rules without you repeating them",
                    "It stores a backup of your files",
                    "It gives Claude permission to edit every file in the folder",
                ],
                "correct_index": 1,
                "hint": "What does a new session not know?",
            },
            {
                "question": "Which line gives Claude something it can act on?",
                "options": [
                    "Be very careful with the data",
                    "Do high-quality work",
                    "Never edit files in bills/. Quote the section number for every provision",
                    "Remember that accuracy matters to our team and to the partners who read this",
                ],
                "correct_index": 2,
                "hint": "Look for a named folder and a specific action.",
            },
            {
                "question": (
                    "Your team uses the same method for checking reading level across six different "
                    "project folders. Where should that method live?"
                ),
                "options": [
                    "In a Skill, so all six folders use one version",
                    "Copied into the CLAUDE.md in each folder",
                    "In the file names",
                    "In your first message each time",
                ],
                "correct_index": 0,
                "hint": "CLAUDE.md describes one folder. What describes a method used in many?",
            },
        ],
    },
    5: {
        "concept": """
A vague request to Claude Code produces a large result that is hard to check. A clear brief produces a result you can verify in minutes, even if you never read the code behind it.

**Five parts of a good brief**

1. **Inputs.** Name the folder or files.
2. **Output.** Name the file you want and what it contains.
3. **Rules.** Say how to handle duplicates, missing values, and anything unclear.
4. **Boundaries.** Say what must not change.
5. **Proof.** Ask for evidence that you can check.

The fifth part matters most when you do not write code. Ask for proof in terms you understand, such as counts, totals, and examples.

**An example**

> *"Read the 12 monthly reports in `reports/`. Create `summary.csv` with one row per month and columns for month, sites live, and completion rate. If a report is missing a value, leave the cell blank and list the report. Do not change anything in `reports/`. When you finish, tell me how many reports you read and show me the source line for three months so I can check them."*

**How to check work you did not write**

- **Count.** You had 12 files. Does the output have 12 rows?
- **Spot check.** Pick three rows and trace each one back to its source.
- **Test the edges.** Look at the first row, the last row, and the strangest file.
- **Compare a total.** Match one number against a figure you already trust.
- **Ask for doubt.** "What did you assume? Where are you least confident?"

If a check fails, tell Claude exactly what you found. "March shows 14 sites and the report says 11" works better than "this looks wrong."

**When you need an engineer**

Get help when the result will run on its own, touch a NeuroFlow system, handle sensitive data, or reach a client. Track 9 covers how engineers review code changes from Claude Code.
""",
        "challenge": {
            "setup": "",
            "scenario": (
                "Your folder `conference-leads` holds 14 spreadsheets (CSV files) from different "
                "events. Each one uses different column names, and some people appear in more than "
                "one file. Some rows have no email address. You need one clean list for follow-up.\n\n"
                "**Current request:** \"Clean up my conference leads.\"\n\n"
                "**Task:** Rewrite this as a clear brief for Claude Code. Cover the inputs, the "
                "output, how to handle duplicates and missing emails, what must not change, and "
                "what proof you want at the end. Four to six sentences is enough."
            ),
            "rubric": (
                "Score the brief against five criteria (20 points each). The learner is not an "
                "engineer. Do not require technical language.\n\n"
                "1. Inputs: names the `conference-leads` folder or the 14 CSV files.\n\n"
                "2. Output: names an output file or clearly describes one combined list, and says "
                "what it contains (for example columns such as name, email, organization, event).\n\n"
                "3. Rules: says how to handle duplicates AND rows with no email. Only one of the two "
                "earns 10 points.\n\n"
                "4. Boundaries: says the original files must not be changed, or asks for a new file "
                "or a copy.\n\n"
                "5. Proof: asks for something checkable, such as row counts before and after, the "
                "number of duplicates removed, a list of flagged rows, or examples to spot check.\n\n"
                "In the hint, name the specific missing part in plain language."
            ),
            "model_answer": (
                "Read the 14 CSV files in the `conference-leads` folder. Create a new file called "
                "`all-leads.csv` with columns for name, email, organization, title, and event. If "
                "the same email appears more than once, keep one row and list every event that "
                "person attended. Put rows with no email in a separate file called `needs-email.csv`. "
                "Do not change the original files. When you finish, tell me how many rows each file "
                "had, how many duplicates you combined, and how many rows are missing an email."
            ),
            "hints": [
                "Claude needs to know which files to read and what single file you want at the end. Did you name both?",
                "Two situations need a rule. What happens when a person appears twice, and what happens when a row has no email?",
                "Protect the original files, and ask for counts you can check, such as rows before and after.",
            ],
        },
    },
}


def render_lesson(lesson_id: int) -> bool:
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        st.error(f"Lesson 7.{lesson_id} not found.")
        return False

    already_done = is_lesson_complete(TRACK_ID, lesson_id)

    st.markdown(lesson["concept"], unsafe_allow_html=True)
    st.markdown("---")

    if already_done and not lesson.get("challenge"):
        st.success("✓ Lesson complete")
        return True

    if lesson.get("quiz"):
        return render_quiz(
            track_id=TRACK_ID, lesson_id=lesson_id,
            questions=lesson["quiz"], label="Knowledge check",
        )

    ch = lesson["challenge"]
    return render_graded_challenge(
        track_id=TRACK_ID, lesson_id=lesson_id,
        scenario=ch["scenario"], broken_example=ch.get("setup", ""),
        rubric=ch["rubric"], model_answer=ch["model_answer"],
        hints=ch["hints"], input_label="Your brief",
        max_chars=2000,
    )
