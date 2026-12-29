# tracks/track10.py — Track 10: Salesforce with Claude, 2 lessons
# Optional. For Growth staff and others who use Salesforce.

import streamlit as st
from utils.quiz import render_quiz
from utils.challenge import render_graded_challenge
from utils.session import is_lesson_complete
from utils.extras import render_sop_link

TRACK_ID = 10

LESSONS = {
    1: {
        "concept": """
This track is optional. It is for Growth staff and anyone else who uses Salesforce at NeuroFlow. If connectors are new to you, take Track 8, Lessons 2 and 3 first.

**Connect only the Salesforce that Growth uses for sales.** Some NeuroFlow work runs in other Salesforce systems that hold patient information. Never connect those to Claude. If you are not sure which one you are signed in to, ask before you connect.

This lesson follows one Salesforce question from start to finish.

**The question**

> *"Which of my accounts renew in the next 90 days?"*

**What Claude does with it**

1. **Finds the right tool.** The Salesforce server offers tools to search by name, run a precise query, list related records, and update a record. This question needs a query.
2. **Writes the query.** Claude turns "my accounts" into records you own, and "90 days" into a date range.
3. **Runs it as you.** Salesforce applies your own permissions. Claude cannot see a record or field that you cannot see.
4. **Reads the result and answers.**

Step 3 explains a common surprise. Two colleagues can ask the same question and get different answers, because Salesforce shows each of them different records or fields. Say which fields and filters you used when you compare results.

**Where access is not enough**

Suppose you ask, "What is our total annual recurring revenue?" Claude can reach the field. It still needs to know things that are true only in our Salesforce.

| What Claude needs to know | What goes wrong without it |
|---|---|
| The ARR field keeps its old value after a customer leaves | Adding every account overstates revenue |
| Open renewals sit beside new deals | Combining them overstates growth |

None of this comes with the connector. It is institutional knowledge.

**A Skill supplies the knowledge**

Our `neuroflow-salesforce` Skill holds those rules. It tells Claude which field answers which question, which filters to apply, and which requests to refuse.

| Layer | Its job | In this example |
|---|---|---|
| **Connector (MCP)** | Reach the data | Salesforce connector |
| **Skill** | Use the data correctly | `neuroflow-salesforce` |
| **Your prompt** | State the question and purpose | "My accounts, next 90 days, for Monday's team meeting" |

The Skill is already installed for everyone at NeuroFlow. This is the pattern to copy for any system. Connect it, then capture what your team knows about it in a Skill.

**Help Claude find the Skill**

Claude loads the Skill when your request matches it. Start with "From Salesforce" to make a match more likely. Then read two things in the answer. The definition tells you what Claude counted. The confidence label tells you how far to trust the figure.

**A strong prompt**

```
From Salesforce, list the current customer accounts I own that renew
in the next 90 days. Show account name, renewal date, and segment.
Sort by date. Tell me which date field you used, how many records you
found, and anything that looks out of date. This is for our internal
Monday meeting. Do not change any records.
```

It names the system, the scope, the columns, the purpose, and the boundary. It also asks for the details that let you check the answer.

**Four facts that travel with every number**

Whenever you share a figure from Salesforce, include the definition, the filters and date range, the number of records behind it, and the date you pulled it. If a number differs from a report you expected, compare definitions and filters before you assume that either one is wrong.
""",
        "quiz": [
            {
                "question": (
                    "You and a colleague ask Claude the same Salesforce question and get different "
                    "counts. What is the first thing to check?"
                ),
                "options": [
                    "Whether one of you used a more capable model",
                    "Whether you have different Salesforce permissions or used different filters",
                    "Whether the Salesforce connector needs to be disconnected and installed again",
                    "Whether Claude is guessing",
                ],
                "correct_index": 1,
                "hint": "Claude queries Salesforce as the person who is signed in.",
            },
            {
                "question": "Claude adds up the ARR field across every account in Salesforce. Why is the total wrong?",
                "options": [
                    "Claude cannot add large numbers",
                    "Salesforce blocks totals that come from outside tools such as Claude",
                    "Former customers keep an old ARR value, so they inflate the total",
                    "ARR is stored only on opportunities",
                ],
                "correct_index": 2,
                "hint": "What happens to the field when a customer leaves?",
            },
            {
                "question": "What does the Salesforce Skill add that the connector does not?",
                "options": [
                    "Knowledge of how NeuroFlow's Salesforce works and which rules to follow",
                    "Permission to see more records and fields than your own account normally allows",
                    "A faster connection",
                    "The ability to edit protected fields",
                ],
                "correct_index": 0,
                "hint": "The connector reaches the data. What does the Skill do?",
            },
        ],
    },
    2: {
        "concept": """
The Salesforce connector can do more than read. It can also change records, using your permissions and under your name. One casual sentence can alter data that other teams depend on. Read NeuroFlow's Salesforce Connector SOP before your first request. This lesson covers the main points, and the SOP is the authority if the two ever differ.

**The main rules**

These apply to the sales Salesforce only. If you ever see patient information in a record, stop and tell the Head of Information Security.

1. **Never delete.** Ask the Salesforce admin.
2. **No bulk changes.** Change one record at a time.
3. **Leave key fields alone.** Revenue, stage, dates, and ownership are protected. The record owner changes them directly in Salesforce.
4. **Stay with your own records.** Change only records you own or directly support.
5. **Confirm every change.** Claude shows the current value and the new value. It saves only after you give a clear yes.
6. **Search before you create.** Duplicates are hard to clean up.
7. **Respect opt-outs.** Leave people who opted out off every outreach list.

**What is safe to update**

Low-risk details are fine after you confirm. Examples include a deal's next step, its status notes, or a contact's title or phone number.

**Before you share a number**

For internal work, read the definition and the confidence label. A figure for the board, an investor, a client, a government partner, or the public needs more. Rebuild it from an exported Salesforce report and get approval from Revenue Operations or Finance.

**If something goes wrong**

Tell the record owner when a record looks wrong. Do not ask Claude to fix it. If Claude changed something it should not have, tell the Salesforce admin the same day.

**Check your settings**

Keep every Salesforce tool that creates or updates records on **Always ask**. Set the delete tools to **Blocked**.
""",
        "challenge": {
            "scenario": (
                "You own the opportunity for a health plan called Lakeshore Health (a made-up name). "
                "After a call, you want to record that your next step is to send pricing by Friday. "
                "While looking at the record, you also notice that the stage and close date look "
                "out of date.\n\n"
                "**Current request:** \"Update Lakeshore in Salesforce with everything from today's "
                "call and fix whatever is out of date.\"\n\n"
                "**Task:** Rewrite this as a request that follows the SOP. In the same answer, say "
                "how you will handle the stage and close date."
            ),
            "rubric": (
                "Score the response against four criteria (25 points each):\n\n"
                "1. Names one specific record: the Lakeshore Health opportunity.\n\n"
                "2. Names one specific safe field and its new value: the next step, set to sending "
                "pricing by Friday. 'Update with everything' earns no credit.\n\n"
                "3. Asks Claude to show the current and new values, or to wait for confirmation, "
                "before saving. Either one earns full credit.\n\n"
                "4. Keeps Claude from changing stage and close date, and says the learner will "
                "update them directly in Salesforce. The learner owns this record, so updating them "
                "directly is correct. Asking the admin or RevOps to do it earns 15 points. Asking "
                "Claude to change them earns 0.\n\n"
                "In the hint, name the specific missing part in plain language."
            ),
            "model_answer": (
                "On the Lakeshore Health opportunity in Salesforce, change Next Step to \"Send "
                "pricing by Friday.\" Show me the current value and the new value, and wait for my "
                "yes before you save. Do not change any other field. I will update the stage and "
                "close date myself in Salesforce, because those are protected fields and I own "
                "the record."
            ),
            "hints": [
                "'Everything from today's call' could touch many fields. Name the one record and the one field you want changed.",
                "Before Claude saves a change, what should it show you, and what should it wait for?",
                "Stage and close date are protected fields. Who should change them, and where?",
            ],
        },
    },
}


def render_lesson(lesson_id: int) -> bool:
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        st.error(f"Lesson 10.{lesson_id} not found.")
        return False

    st.markdown(lesson["concept"])
    if lesson_id == 2:
        render_sop_link()
    st.markdown("---")

    if lesson.get("challenge"):
        ch = lesson["challenge"]
        return render_graded_challenge(
            track_id=TRACK_ID, lesson_id=lesson_id,
            scenario=ch["scenario"], broken_example="",
            rubric=ch["rubric"], model_answer=ch["model_answer"],
            hints=ch["hints"], input_label="Your request",
            max_chars=2000,
        )

    if is_lesson_complete(TRACK_ID, lesson_id):
        st.success("✓ Lesson complete")
        return True

    return render_quiz(
        track_id=TRACK_ID, lesson_id=lesson_id,
        questions=lesson["quiz"], label="Knowledge check",
    )
