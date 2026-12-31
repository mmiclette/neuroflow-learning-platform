# tracks/track5.py — Track 5: Plugins, Connectors, and Integrations

import streamlit as st
from utils.quiz import render_quiz
from utils.challenge import render_graded_challenge
from utils.session import is_lesson_complete, complete_lesson
from utils.grading import call_sandbox

TRACK_ID = 5

SAMPLE_CSV = """Site,Completion Rate (%),Responses,Target (%)
Meadows Health,87,214,80
Riverside Clinic,72,189,80
Valley Behavioral,91,308,80
Summit Mental Health,65,142,80
Harbor Wellness,78,267,80
Greenfield Center,58,98,80
Northside Clinic,83,176,80
Eastbridge Health,69,234,80
Lakewood Institute,94,412,80
Pinecrest Counseling,77,155,80"""

LESSONS = {
    1: {
        "concept": """
A connector is an authenticated link between Claude and another service. It lets Claude find
information in that service and, when you allow it, take action there. Manage your connectors
on the **Plugins** page in the left sidebar. If your sidebar still says **Customize**, look under
**Customize → Connectors**. Use the **+** menu in a conversation to turn them on or off for
that conversation.

**Setting up a connector for the first time**

When you add a connector, Claude walks you through an OAuth authorization flow.
You'll be redirected to the external service to grant access, then returned to Claude
once authorization completes. Some systems require admin permissions before that
authorization will succeed. If a connector fails to connect, confirm that your account
in the external system has the necessary access level before troubleshooting further.

On our Team plan, an owner decides which connectors are available to NeuroFlow. You then sign in
to each one with your own account, so Claude can reach only what you can reach. If a connector
is missing, ask your Claude admin.

**How Claude uses connectors**

Connectors are not passive. When you enable a connector, Claude reads it as an available
capability and will invoke it autonomously when your prompt calls for it. Ask Claude to
find a contact with HubSpot enabled, and Claude will query HubSpot without waiting for
an explicit instruction to do so. Specific prompts produce better-targeted retrieval.
Vague requests increase the chance Claude pulls from the wrong source or retrieves
more than you need.

**Context window implications**

When Claude pulls data from a connector, that content occupies space in the context
window. A large Salesforce record or a lengthy Slack thread can crowd out other content
and cause Claude to miss earlier instructions in the conversation. If you are working
with data-heavy connectors, keep conversations focused and avoid loading multiple large
records in a single session.

**Read actions vs. write actions**

Not all connector capabilities carry the same risk. Read actions retrieve information
without changing anything. Searching emails, pulling a Salesforce record, and viewing a
Slack channel all fall into this category. Write actions modify real data in live systems.
Logging notes, creating tasks, sending messages, and updating records are write actions.

You can set each tool in a connector to **Always allow**, **Always ask**, or **Blocked**. An admin may
have already limited some of them. Keep write actions on **Always ask**. Claude then shows you
what it plans to do and waits for your answer. Read the details before you approve, including
the recipient, the record, and the new value.

**Connector capabilities at a glance**

Each connector has a defined scope, which can change as services add features. Google Drive reads and searches files. Gmail reads,
drafts, and sends email. Google Calendar reads events and creates new ones. Slack reads
channel messages and can send or draft messages. HubSpot reads and writes contacts,
companies, deals, and notes. Salesforce reads and writes CRM records, and optional Track 10 covers our
rules for using it. Connect only the sales Salesforce, because other Salesforce systems here hold
patient information. Asana reads and
creates tasks. Monday reads and updates board items. Understanding what a connector can
modify helps you decide what to enable and what to leave off.

**Disconnecting a connector**

You can disconnect a connector at any time. Open it from the **Plugins** page, then choose **Disconnect** in its three-dot menu. Disconnecting removes Claude's access to that system. It does not affect
the external system itself or any data already stored there.

**Data policy applies to connectors**

Connecting a data source to Claude brings its contents into the conversation. The same
rule applies as with any Claude input: do not connect any source that contains PHI. A
Snowflake database with patient assessment scores, or any system containing identifiable
patient information, must not be connected to Claude Teams. Analyze that data in tools
that operate under NeuroFlow's HIPAA agreements.
""",
        "quiz": [
            {
                "question": (
                    "NeuroFlow's patient assessment data lives in Snowflake. A data analyst wants "
                    "to use Claude to analyze behavioral health outcomes from that data. A Snowflake "
                    "connector is available in the directory. What is the right approach?"
                ),
                "options": [
                    "Connect the Snowflake connector so Claude can query the data directly",
                    "Connect Snowflake, but prompt Claude to not pull in any data at the individual level into the Claude environment",
                    "Do not connect Claude Teams account to Snowflake, because the data contains PHI",
                    "Use the Data plugin, which operates under a separate HIPAA-compliant framework",
                ],
                "correct_index": 2,
                "hint": "Before connecting any data source, identify what category of information it contains.",
            },
            {
                "question": (
                    "A BD team member asks Claude to pull up recent emails from gmail over the "
                    "past month with a health system partner before a call. The Gmail connector "
                    "is active. What does Claude do?"
                ),
                "options": [
                    "Tells the user to forward the relevant emails into the conversation manually",
                    "Calls the Gmail connector and retrieves the emails directly",
                    "Searches its training data for information about that health system",
                    "Asks the user to copy the email thread into the chat before proceeding",
                ],
                "correct_index": 1,
                "hint": "The connector creates a live bridge — Claude retrieves from the source directly.",
            },
            {
                "question": (
                    "After a discovery call, a BD team member used Claude to log call notes to "
                    "the Salesforce opportunity and create a Monday task for the agreed follow-up. "
                    "The task was created, but several fields were left blank. Why did that happen, "
                    "and what would the team member need to do differently?"
                ),
                "options": [
                    "Claude doesn't have permission to write to Monday.com fields",
                    "The BD team member didn't specify the field values in their prompt",
                    "The Salesforce connector interfered with the Monday connector",
                    "Monday.com requires an admin to pre-configure field defaults before Claude can populate them",
                ],
                "correct_index": 1,
                "hint": (
                    "The task itself was created, so write access is not the issue. Think about "
                    "what Claude needs in order to fill in a field value."
                ),
                "option_hints": {
                    0: (
                        "Permission errors would have prevented the task from being created at all. "
                        "The task exists, so the connector has write access. Think about what "
                        "information Claude needs before it can fill in a field."
                    ),
                    2: (
                        "Each connector operates independently on its own platform. One connector "
                        "completing its action doesn't block or affect the other. Focus on what "
                        "was missing from the original request."
                    ),
                    3: (
                        "Admin configuration controls what fields exist in Monday, not what values "
                        "go into them. Claude can populate any writeable field, but only if the "
                        "user tells it what to put there."
                    ),
                },
            },
        ],
    },
    2: {
        "concept": """
To understand plugins, you need to understand the three components they bundle: skills, connectors, and MCP servers.

| Component | What it does |
|---|---|
| **Skill** | A reusable, domain-specific prompt pattern that applies specialized reasoning or output defaults to a task. A skill for regulatory document review, for example, tells Claude how to read a federal rule: what to look for, how to structure findings, and what level of precision to apply. Claude can load a skill when your request matches it, or you can type "/" and choose one. |
| **Connector** | An authenticated link to an external service that lets Claude retrieve data from or take actions in that system. Connectors inside a plugin come pre-configured for the workflow the plugin is designed to support. A Sales plugin might bundle connectors for your CRM and your email platform. A Legal plugin might include connectors for regulatory databases and document storage. |
| **MCP server** | The underlying mechanism that makes a connector work. MCP stands for Model Context Protocol, an open standard that defines how Claude communicates with external tools and services. Most connectors run through Anthropic's cloud infrastructure. Some plugins bundle local MCP servers that run directly on your machine instead. The distinction matters for security, which the lesson covers below. |

A plugin bundles a curated set of skills, connectors, and in some cases local MCP servers into a single installable package configured for a specific role or workflow. Installing a plugin means Claude enters a task already equipped with the reasoning patterns and service integrations that role requires, without you building that context from scratch each time.

This is the practical difference between connectors and plugins. A connector answers: where can Claude go? A plugin answers: what can Claude do once it gets there, and how should it think when it arrives?

**Where plugins are available**

A plugin you add is saved to your account and works in regular conversations and in Claude Code. One exception matters. A plugin that includes a local MCP server works only in the Claude desktop app, because that server runs on your computer.

Find plugins on the **Plugins** page in the left sidebar. If your sidebar still says **Customize**, look there. NeuroFlow's Claude admin decides which ones are available and may install some for you.

**Plugins relevant to NeuroFlow roles**

| Plugin | What it bundles |
|---|---|
| **Data plugin** | Skills for querying structured data and rendering charts alongside connectors to data sources your workflow depends on. Claude can already calculate and chart a file you attach. The plugin adds a consistent method, so an analyst does not have to describe the approach each time. |
| **Legal plugin** | Regulatory document review skills and compliance research patterns. An engineering lead reviewing a CMS final rule for API and interoperability compliance requirements gets specialized reasoning applied automatically. The plugin knows how to read regulatory language, surface relevant technical provisions, and structure findings without being prompted to do so each time. |
| **Sales plugin** | Deal coaching, pipeline reasoning, and outreach generation skills alongside CRM connectors. A BD team member drafting a five-part outreach sequence gets structural defaults and sequencing logic that a standard prompt would have to specify manually. |
| **Engineering plugin** | Code review patterns, architecture decision frameworks, and incident documentation workflows for technical staff. |

Anthropic maintains the full plugin library on GitHub and continues expanding it with categories including finance, marketing, HR, design, and operations.

**When to use vs. skip a plugin**

Use a plugin when the task falls squarely within a domain category and you want specialized skills and connectors applied automatically across the session. Skip it when a well-crafted prompt handles the task. A single outreach email drafted with a strong prompt does not need the Sales plugin. Plugins add context overhead and increase session compute consumption. Use the simplest approach that achieves the result.

**Using individual skills across roles**

Plugins are designed for specific roles, but you do not need to engage the full package. Each plugin's skills surface as individual slash commands you can invoke on demand. If one or two skills from the Legal or Sales plugin are useful to your workflow, trigger those without activating everything else the plugin contains.

**Building and customizing plugins**

Plugin Create is a built-in plugin that walks you through building a plugin from scratch. You can also start from any Anthropic-built template and modify it. After you add a plugin, open it from the **Plugins** page to see and manage the skills and connectors it includes.

On Team and Enterprise plans, workspace owners can distribute plugins across the organization through plugin marketplaces. Admins can auto-install a plugin for specific groups, make it available for self-service installation, or mark it required. Required plugins cannot be removed by individual users. If NeuroFlow builds internal plugins tailored to its workflows, this is the distribution path for deploying them across the team.

**Where plugins come from**

Anthropic's official plugin library is the primary source and the safest starting point. A broader community ecosystem has developed around Claude plugins, with third-party developers publishing plugins through GitHub repositories and independent directories. These community plugins are real, and some are useful, but they are built and maintained outside of Anthropic's review process.

For NeuroFlow, community plugins require more scrutiny than Anthropic-built ones. The section below explains why. The practical guidance is to start with the Anthropic library, use organization-managed plugins distributed by your admin, and ask the Head of Information Security to review any third-party plugin before you install it on a work device.

**Security note**

Plugins may include local MCP servers that run directly on your computer rather than through Anthropic's cloud. A local MCP server operates with the same permissions as any other program you run on your machine. A plugin from an untrusted source could use that access in ways you did not intend. This is the specific risk that community plugins introduce. Only install plugins from sources you trust, and treat any plugin that requests local MCP server permissions as requiring explicit review before installation on a work device.
""",
        "quiz": [
            {
                "question": (
                    "A NeuroFlow product manager needs to review a 40-page CMS final rule for "
                    "compliance requirements relevant to behavioral health technology vendors. "
                    "They want Claude to apply specialized regulatory document review reasoning "
                    "automatically across the session without specifying it in every prompt. "
                    "Which plugin fits this task?"
                ),
                "options": [
                    "Operations: it handles process documentation and vendor management",
                    "Legal: it adds document review and compliance research skills",
                    "Productivity: it manages tasks and context across workstreams",
                    "Data: it analyzes structured datasets and renders charts",
                ],
                "correct_index": 1,
                "hint": "Match the plugin to the domain category — what type of work is this task?",
            },
            {
                "question": (
                    "A plugin you want includes a local MCP server from a developer you do not know. "
                    "What should you do?"
                ),
                "options": [
                    "Install it, because plugins cannot affect your computer",
                    "Install it, then turn it off when you are not using it",
                    "Ask the Head of Information Security to review it before you install it",
                    "Install it in the browser instead",
                ],
                "correct_index": 2,
                "hint": "A local server runs on your computer with your access.",
            },
        ],
    },
    3: {
        "concept": """
Connectors and plugins do not replace a clear prompt. A vague connector prompt produces
unfocused results. A vague data prompt produces description instead of analysis. The tools give
Claude reach, and your prompt gives it direction.

You can use several connectors, skills, and plugins in one conversation. If a task needs live
data from Google Drive and a chart, ask for both.

**Prompting for connectors — four required properties**

1. **Name the specific service.** "Check my email" leaves Claude to decide where to look.
   "Search my Gmail for emails from Meadows Mental Health in the last 30 days" gives Claude
   a retrievable scope in a specific system.

2. **Define a time window or retrieval scope.** Without one, Claude retrieves broadly.
   A time window — last 30 days, this week, since January 1 — focuses the retrieval.

3. **Specify the output structure.** Name sections, format, and word count before Claude
   starts generating. "Produce a five-sentence account summary with three named sections"
   produces a structured deliverable.

4. **State the purpose.** A brief for a colleague before a call reads differently than a
   Salesforce note. Telling Claude what the output is for shapes how it frames the synthesis.

**Prompting for data analysis**

The most common mistake is asking Claude to describe data when the goal is to analyze it.
"Describe the trends in this CSV" produces prose. "Calculate the average completion rate
per site, identify the three highest and three lowest performers, and generate a bar chart
ranked descending" produces a ranked chart with calculated values.

Name the calculation, the ranking logic, the chart type, and the sort order.

**Prompting for Monday**

Monday board items have defined fields — item name, status, assignee, due date, priority.
A prompt that names the board, defines the item, and lists the field values produces a clean
board update. A prompt that says "add this to Monday" leaves Claude to guess the board,
the item name, and every field.
""",
        "sandbox_lesson": True,
        "data_challenge": {
            "scenario": (
                "You are a program manager reviewing PHQ-9 assessment data across 10 sites. "
                "The table below shows the number of assessments sent and the completion rate "
                "at each site. Claude can run calculations and generate charts "
                "directly from this data.\n\n"
                "Write a prompt that asks Claude to:\n"
                "- Calculate the volume-weighted average completion rate across all sites\n"
                "- Identify sites where high assessment volume and low completion rate overlap "
                "(e.g. more than 300 assessments sent and below 75% completion) — these are "
                "the highest-risk combinations\n"
                "- Produce a bar chart of completion rates sorted from lowest to highest, "
                "with a threshold line at 80%\n\n"
                "Your prompt should be specific enough that Claude knows exactly what to "
                "calculate, how to sort the chart, and where to draw the threshold.\n\n"
                "\n| Site | Assessments sent | Completion rate |\n"
                "| --- | --- | --- |\n"
                "| Riverside | 340 | 71% |\n"
                "| Oakland | 210 | 88% |\n"
                "| Sacramento | 480 | 64% |\n"
                "| Fresno | 190 | 82% |\n"
                "| Stockton | 520 | 56% |\n"
                "| Modesto | 155 | 79% |\n"
                "| San Jose | 290 | 91% |\n"
                "| Bakersfield | 410 | 68% |\n"
                "| Santa Rosa | 175 | 85% |\n"
                "| Redding | 220 | 73% |\n"
            ),
            "rubric": (
                "Score the prompt against three criteria (33 points each, rounded to 100):\n\n"
                "1. Asks for the volume-weighted average completion rate — not just a simple "
                "average. The prompt must reference both volume (assessments sent) and "
                "completion rate in the calculation request.\n\n"
                "2. Identifies high-risk sites using numeric thresholds for both volume AND "
                "completion rate — e.g. 'more than 300 assessments and below 75%'. A prompt "
                "that says 'high volume and low completion' without defining the cutoffs "
                "earns partial credit only (15 points). Both thresholds must be explicit "
                "for full marks.\n\n"
                "3. Names a bar chart sorted from lowest to highest (or equivalent ascending "
                "order) with a reference or threshold line at 80% (or similar).\n\n"
                "If any criterion is missing or incomplete, name it specifically in the hint "
                "— e.g. 'Your prompt asks Claude to identify high-risk sites but does not "
                "define what counts as high volume or low completion — Claude will have to "
                "guess where the cutoff is.' Never give generic feedback."
            ),
            "model_answer": (
                "Using the assessment data in the table, calculate the volume-weighted average "
                "completion rate across all 10 sites. Identify any sites where assessments "
                "sent exceeds 300 and completion rate is below 75% — these are the "
                "highest-risk combinations. Generate a bar chart of completion rates sorted "
                "from lowest to highest and add a reference line at 80%."
            ),
            "hints": [
                "A volume-weighted average weights each site's completion rate by how many "
                "assessments it sent — sites with more assessments count more. Make sure your "
                "prompt asks for this specifically, not just an average.",
                "Your prompt needs numeric cutoffs for both volume and completion rate to "
                "identify high-risk sites — e.g. 'more than 300 assessments sent and below "
                "75% completion.' Without numbers, Claude decides what high and low mean.",
            ],
        },
    },
    4: {
        "concept": """
[[PLUGIN_UI_DIAGRAM]]


**Choosing the right approach**

Prompts, projects, skills, connectors, and plugins can each produce outputs that look similar on the surface. Knowing which to reach for prevents two equally common mistakes: over-engineering a simple task by adding tools it does not need, and under-powering a complex one by leaving out the tool that makes it possible.

**Prompt or Project**

When all inputs are in the conversation and the deliverable is text, a prompt is all you need. This covers more ground than most people expect. Policy briefs, outreach emails, competitive analyses, and go-to-market strategies are all prompt-only tasks as long as the inputs are present and the output is written content.

Use a Project when that work repeats across multiple conversations and you want Claude to remember your context, preferences, and standards without re-explaining them each time. A Project does not change what Claude can do. It changes how consistently Claude shows up across sessions.

**Skills**

Skills define how Claude approaches a specific type of task. They carry the domain knowledge, formatting standards, and workflows Claude needs to do that work well. Activate a skill in any chat and it applies immediately, no setup required. Use a skill when you want Claude to apply consistent expertise to a recurring task like building a slide deck, reviewing a contract, or setting up an RFP response, without explaining your requirements each time.

**Connectors**

Connectors give Claude access to external tools like Slack, Google Drive, or HubSpot. Use a connector when the task requires Claude to pull live data or take action in another tool, like summarizing a document from Drive or posting an update to Slack. Connectors solve access problems. They do not define how Claude works once it has the information, and they do not automate multi-step processes on their own.

**Plugins**

A plugin bundles skills and connectors into one package for a job function. A sales plugin, for example, can teach Claude your sales process and connect it to your CRM. Use a plugin when a team wants the same setup without each person assembling it.

**Schedules**

Repeating work is a separate decision. You can schedule a task whether it uses a prompt, a skill, a connector, or a plugin. Track 6 covers scheduled tasks.

**Combination**

Many tasks use more than one layer. A workflow that pulls documents from Google Drive and applies a consistent framework needs a connector to reach the files and a skill to define the analysis. If your whole team needs that same pair, package it as a plugin.

**The simplicity principle**

Use the lightest combination that achieves the result. Each added layer increases overhead and potential failure points. For team members who hit usage limits frequently, simplifying the tool stack is the first corrective step.
""",
        "quiz": [
            {
                "question": (
                    "A NeuroFlow communications manager is writing a 300-word LinkedIn post "
                    "announcing NeuroFlow's participation in a new federal program. All relevant "
                    "details are in a PDF they have attached to the conversation. "
                    "What is the right approach?\n\n"
                    "A) Prompt only\n"
                    "B) Connector\n"
                    "C) Plugin\n"
                    "D) Combination — connector and plugin"
                ),
                "options": [
                    "A) Prompt only — all source material is attached and the deliverable is text",
                    "B) Connector — LinkedIn requires a connector to draft and post",
                    "C) Plugin — the Marketing plugin is required for social content",
                    "D) Combination — the Marketing plugin plus a connector to pull program details",
                ],
                "correct_index": 0,
                "hint": "Everything Claude needs is attached. What would another layer add?",
            },
            {
                "question": (
                    "A NeuroFlow data analyst has six months of PHQ-9 completion rates by site in a "
                    "CSV on her desktop. The file has no patient-level data. She needs one ranked bar "
                    "chart. What is the right approach?"
                ),
                "options": [
                    "Attach the file and ask for the chart, naming the sort order",
                    "Set up a connector, because Claude cannot read files",
                    "Install a plugin, because Claude cannot make charts without one",
                    "Build a plugin for the analytics team first",
                ],
                "correct_index": 0,
                "hint": "Claude can calculate and chart an attached file. What is the lightest approach?",
            },
            {
                "question": (
                    "A program manager needs a trend comparison from two site-level reports in a shared "
                    "Google Drive folder. She wants it done with the same method her team uses every "
                    "quarter, which is saved as a Skill. What does she need?"
                ),
                "options": [
                    "The Skill only, because it can reach any file",
                    "The Google Drive connector only, because it knows the team's method",
                    "The Google Drive connector to reach the files and the Skill to apply the method",
                    "Neither, because a prompt can always replace both",
                ],
                "correct_index": 2,
                "hint": "One solves access. The other solves method.",
            },
            {
                "question": (
                    "The Growth team wants every member to have the same three skills and the same two "
                    "connectors, set up the same way. What fits best?"
                ),
                "options": [
                    "A longer prompt that everyone copies",
                    "A plugin that packages the skills and connectors together",
                    "A separate Project for each person",
                    "A scheduled task",
                ],
                "correct_index": 1,
                "hint": "Which option delivers one setup to many people?",
            },
        ],
    },
}


def _render_data_sandbox(lesson_id: int) -> bool:
    """Lesson 5.3 sandbox — simulate Data plugin with embedded CSV."""
    state_key = f"sandbox_{TRACK_ID}_{lesson_id}"
    if state_key not in st.session_state:
        st.session_state[state_key] = {"submitted": False, "output": ""}
    ss = st.session_state[state_key]

    st.markdown("---")
    st.markdown("### Live sandbox — Data plugin simulation")
    st.markdown(
        "The table below shows a 10-row sample CSV of PHQ-9 completion rates by site. "
        "Write a prompt that produces **at least one calculated result and one chart**. "
        "Specify the chart type and sort order explicitly rather than asking Claude to describe."
    )
    st.code(SAMPLE_CSV, language="text")

    MODEL_ANSWER_53 = (
        "Using the PHQ-9 completion rate data provided, calculate the average completion "
        "rate per site. Identify the three highest and three lowest performers. Generate "
        "a bar chart ranked by completion rate descending. Add a one-sentence interpretation "
        "below the chart noting which sites are below the 80% target."
    )

    if ss["submitted"]:
        st.success("✓ Sandbox complete")
        st.markdown("**Your output:**")
        st.markdown(
            f'<div style="background:#F0FBF9;border:1px solid #2EA799;border-radius:6px;'
            f'padding:14px;font-size:13px;line-height:1.7;">{__import__("html").escape(ss["output"]).replace(chr(10), "<br>")}</div>',
            unsafe_allow_html=True,
        )
        st.markdown("**What a strong prompt includes:**")
        st.markdown(
            '- A specific calculation (e.g. average rate per site, highest/lowest performers)\n'
            '- An explicit chart type and sort order\n'
            '- A benchmark or threshold to interpret against (e.g. 80% target)\n'
            '- A one-sentence interpretation so the output is self-explanatory'
        )
        st.markdown(f"**Example prompt:**\n\n> {MODEL_ANSWER_53}")
        return True

    input_key = f"{state_key}_input"
    st.text_area(
        "Your prompt:", value="", key=input_key,
        height=140, label_visibility="collapsed",
        placeholder="Write a prompt asking Claude to calculate results and produce a chart from the data above. Specify the chart type and what you want calculated.",
    )
    col1, _ = st.columns([1, 5])
    with col1:
        if st.button("Submit →", key=f"{state_key}_submit", type="primary"):
            prompt = st.session_state.get(input_key, "").strip()
            if not prompt:
                st.warning("Enter a prompt before submitting.")
                return False
            full_prompt = (
                f"Here is a CSV of PHQ-9 completion rates by site:\n\n{SAMPLE_CSV}\n\n{prompt}"
            )
            with st.spinner("Calling Haiku…"):
                output = call_sandbox(full_prompt)
            ss["output"] = output
            ss["submitted"] = True
            complete_lesson(TRACK_ID, lesson_id)
            st.rerun()
    return False


def render_lesson(lesson_id: int) -> bool:
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        st.error(f"Lesson 5.{lesson_id} not found.")
        return False

    already_done = is_lesson_complete(TRACK_ID, lesson_id)
    # Handle inline HTML and diagram sentinels in concept
    import re as _re
    concept = lesson["concept"]

    # Sentinels map a placeholder token to a diagram id registered in
    # components.diagrams. Adding a new one here is all it takes to embed
    # a full HTML component inline at the sentinel's location.
    _sentinels = {
        "[[PLUGIN_UI_DIAGRAM]]": "plugin_ui_diagram",
    }

    def _render_text_segment(text):
        if not text.strip():
            return
        if "<p " in text or "<div " in text or "<img " in text:
            parts = _re.split(r'(<(?:p|div)\b[^>]*>.*?</(?:p|div)>|<img\b[^>]*/?>)', text, flags=_re.DOTALL)
            for part in parts:
                if not part.strip():
                    continue
                stripped = part.lstrip()
                if stripped.startswith('<p ') or stripped.startswith('<div ') or stripped.startswith('<img '):
                    st.markdown(part, unsafe_allow_html=True)
                else:
                    st.markdown(part)
        else:
            st.markdown(text)

    _active_sentinel = next((s for s in _sentinels if s in concept), None)
    if _active_sentinel:
        import streamlit.components.v1 as components
        from components.diagrams import get_diagram, get_diagram_height
        diagram_id = _sentinels[_active_sentinel]
        segments = concept.split(_active_sentinel)
        for i, segment in enumerate(segments):
            _render_text_segment(segment)
            if i < len(segments) - 1:
                html = get_diagram(diagram_id)
                height = get_diagram_height(diagram_id)
                if html:
                    components.html(html, height=height, scrolling=True)
    else:
        _render_text_segment(concept)
    st.markdown("---")

    if already_done:
        if not (lesson.get("sandbox_lesson") or lesson.get("challenge")):
            st.success("✓ Lesson complete")
            return True

    if lesson.get("sandbox_lesson"):
        dc = lesson.get("data_challenge")
        if dc:
            return render_graded_challenge(
                track_id=TRACK_ID, lesson_id=lesson_id,
                scenario=dc["scenario"], broken_example="",
                rubric=dc["rubric"], model_answer=dc["model_answer"],
                hints=dc["hints"], input_label="Your data analysis prompt",
                max_chars=1500, single_attempt=True,
            )
        return _render_data_sandbox(lesson_id)

    if lesson.get("quiz"):
        return render_quiz(
            track_id=TRACK_ID, lesson_id=lesson_id,
            questions=lesson["quiz"], label="Knowledge check",
        )

    st.info("Content coming soon.", icon="🔜")
    return False
