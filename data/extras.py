# data/extras.py
# Content that sits around the lessons: the Start here path, hands-on
# exercises, and the Get help contacts.

# About an hour. (track, lesson) in the order a new learner should take them.
START_HERE = [(2, 2), (2, 5), (3, 1), (2, 4), (4, 1), (5, 1), (6, 1), (8, 3)]

PRACTICE_FILE = "assets/practice/conference-leads-practice.zip"

# Get help contacts. Real names, channels, and links go in Streamlit secrets
# under [help], because this repository is public. See README.
# key: (question, who answers it)
HELP_ITEMS = {
    "adoption_lead": ("How do I use Claude for my work?", "Your AI Adoption Lead"),
    "claude_admin": ("Why can't I see a feature or connector?", "Claude admin"),
    "security": ("Is this data, tool, or plugin allowed?", "Head of Information Security"),
    "clinical": ("A partner asked about patient safety or suicide risk", "Clinical leadership"),
    "contracting": ("A partner sent an AI questionnaire or opened a review", "Contracting"),
    "legal": ("A partner asked if we comply with a law", "Legal"),
    "data_science": ("A partner asked how a model works", "Data Science"),
}

# Hands-on exercises, shown below the lesson. Ungraded.
# "check" is hidden until the learner opens it.
TRY_IT = {
    (7, 3): {
        "minutes": 10,
        "practice_file": True,
        "body": """
Download the practice folder and unzip it. It holds four small files of made-up conference attendees.

1. Open the **Code** tab, choose **Local**, and select the unzipped folder.
2. Set the mode to **Plan** or **Manual**.
3. Paste this request.

```
Look through this folder and tell me what is in it. For each file,
give the number of rows and the column names. Do not change, move,
or create any files.
```

If you cannot open the Code tab, use **Get help** on the home page.
""",
        "check": """
Claude should find **4 files** and **34 rows** of people in total. The files use different column names for the same information. Nothing in the folder should have changed.
""",
    },
    (7, 4): {
        "minutes": 5,
        "practice_file": True,
        "body": """
Use the practice folder from Lesson 3.

1. Start a session in the folder and type `/init`.
2. Read the CLAUDE.md that Claude drafts.
3. Add one rule that Claude could not have known, such as "Never edit the original CSV files."
4. Start a new session and ask, "What rules apply in this folder?"
""",
        "check": """
The new session should repeat your rule without you typing it again. If it does not, confirm that CLAUDE.md is saved in the folder you opened.
""",
    },
    (7, 5): {
        "minutes": 15,
        "practice_file": True,
        "body": """
Run a real version of your brief on the practice folder. Change the folder name to `conference-leads-practice` and the number of files to four. Then check the result with the steps in this lesson before you open the answer.
""",
        "check": """
| Check | Correct result |
|---|---|
| Rows across the four files | 34 |
| Rows with no email | 3 |
| Different email addresses | 21 |
| Repeat rows that were combined | 10 |

One address appears in capital letters in one file and in lowercase in another. If you got 22 addresses, Claude counted that person twice. Ask Claude to ignore capitalization, and add that rule to your brief.
""",
    },
    (8, 1): {
        "minutes": 5,
        "body": """
Give Claude a small task that takes several steps.

```
Search the web for the two most recent CMS announcements about
behavioral health. Give me the title, date, and link for each one.
Stop after two. Do not save, send, or post anything.
```

Open the steps that Claude shows while it works.
""",
        "check": """
Find each part of the loop in the steps. What did Claude do first? What did it learn from the result? How did it know it was finished? Open both links and confirm the dates.
""",
    },
    (8, 3): {
        "minutes": 5,
        "body": """
Practice on a tool you already use. This request only reads.

1. In a new conversation, turn on **one** connector, such as Slack or Atlassian.
2. Name one channel, project, or page that has no PHI or private content.
3. Paste this request and fill in the blank.

```
Using only ______, list the three most recent decisions or updates.
Include a link and a date for each one. Do not change, post, or send
anything.
```
""",
        "check": """
Open each link. Did Claude stay in the place you named? Is each date right? Then open the connector's settings and confirm that tools that write are set to **Always ask**.
""",
    },
    (8, 4): {
        "minutes": 10,
        "body": """
Pick a weekly task of your own that uses two tools. Fill in the four-column table from this lesson for it. Then ask Claude to find the gaps.

```
Here is my plan for a two-step task. Tell me what could go wrong at
each step and what I left out. Do not run the task.
```
""",
        "check": """
Look for three common gaps. The plan does not say what to do when nothing is found. It does not say who will see the result. It does not say where Claude should wait for you.
""",
    },
}
