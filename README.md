# NeuroFlow AI Learning Platform

Internal self-paced learning platform for NeuroFlow staff. Ten tracks, from AI fundamentals through Claude Code, MCP, and engineering practice. Two are optional and role-based. Built with Streamlit. 53 lessons.

## Quick deploy

### 1. Clone and install

```bash
git clone <your-repo-url>
cd neuroflow-ai-learning
pip install -r requirements.txt
```

### 2. Configure API key

Create `.streamlit/secrets.toml` (gitignored):

```toml
ANTHROPIC_API_KEY = "sk-ant-..."
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-supabase-publishable-key"
```

### 3. Run locally

```bash
streamlit run app.py
```

### 4. Deploy to Streamlit Cloud

1. Push repo to GitHub (public or private)
2. Go to [share.streamlit.io](https://share.streamlit.io) → New app
3. Select repo, branch `main`, entry point `app.py`
4. Settings → Secrets → paste your `secrets.toml` content
5. Deploy

---

## Curriculum

| Track | Title | Level | Lessons |
|---|---|---|---|
| 1 | AI fundamentals | Foundation | 4 |
| 2 | Claude fundamentals | Foundation | 5 |
| 3 | Prompt engineering | Foundation | 9 |
| 4 | Skills and projects | Intermediate | 8 |
| 5 | Plugins, connectors, and integrations | Intermediate | 4 |
| 6 | Handing off tasks to Claude | Intermediate | 6 |
| 7 | Claude Code for every team | Intermediate | 5 |
| 8 | MCP and connected agents | Intermediate | 4 |
| 9 | Building with Claude: engineering practice (optional) | Advanced | 6 |
| 10 | Salesforce with Claude (optional) | Intermediate | 2 |

**53 lessons across ten tracks. Each track ends with a certificate.**

Tracks 1 to 8 are for all staff. Track 9 is for engineers and technical staff. Track 10 is for Growth staff and others who use Salesforce. Any track with an `audience` value in `data/curriculum.py` appears under "Optional, by role" on the home page.

**Lesson IDs are permanent.** Saved progress is stored by track and lesson number. Add new lessons at the end of a track. Do not renumber existing ones.

---

## Get help contacts and links

The home page shows a Get help box, and Track 10 links to the Salesforce SOP. This repository is public, so keep real contacts and links in Streamlit secrets. These are optional. Without them, the box shows only the role to ask.

```toml
[help]
adoption_lead = "#channel or name"
claude_admin = "#channel or name"
security = "#channel or email"
clinical = "#channel or email"
contracting = "#channel or email"
legal = "#channel or email"
data_science = "#channel or email"
salesforce_sop_url = "https://..."
```

The Start here path, hands-on exercises, and help questions live in `data/extras.py`.

---

## Key mechanics

**Quiz failure rule:** Three wrong answers on any quiz lesson forces a lesson restart. No continuation until the learner confirms restart. Counter is per-lesson, not per-question.

**Graded challenge flow:** Single text submission → Haiku scores against a rubric → score returned with explanation → model answer revealed after the third failure. Passing threshold: 70/100.

**Lesson 3.2 single-attempt:** Submit once, always advance regardless of score. Haiku returns an explanation of what was and wasn't covered.

**Saved progress:** Supabase stores one row per learner, keyed on work email. See `utils/persistence.py` for the table schema. The sign-in screen checks only that the address ends in `@neuroflow.com`. It does not verify who is typing.

**Review dates:** Each lesson footer shows the last review and the next due date. Set `last_reviewed` on a lesson in `data/curriculum.py` after you check its content. The default lives in `app.py`.

**Certificates:** Learner enters their name on the certificate page after completing all lessons in a track. Certificate renders as a printable HTML view with NeuroFlow branding.

---

## Project structure

```
app.py                     # Entry point — routing, page renders, global CSS
requirements.txt
data/
  curriculum.py            # All track and lesson metadata (source of truth)
  extras.py                # Start here path, hands-on exercises, Get help questions
utils/
  session.py               # Session state, navigation helpers, progress tracking
  quiz.py                  # Quiz component — 3-wrong-answer restart rule
  field_challenge.py       # Graded challenge with several labeled fields
  challenge.py             # Graded challenge component — 3-attempt model answer reveal
  grading.py               # Anthropic API calls (Haiku grading + sandbox)
  sandbox.py               # Live and comparison sandbox renderers
  persistence.py           # Supabase progress storage
  extras.py                # Renders Start here, exercises, and Get help
  certificate.py           # Certificate HTML generator and print view
components/
  diagrams.py              # Diagrams as Python string constants
tracks/
  track1.py                # AI fundamentals (4 lessons)
  track2.py                # Claude fundamentals (5 lessons)
  track3.py                # Prompt engineering (9 lessons)
  track4.py                # Skills and projects (8 lessons)
  track5.py                # Plugins, connectors, and integrations (4 lessons)
  track6.py                # Handing off tasks to Claude (6 lessons)
  track7.py                # Claude Code for every team (5 lessons)
  track8.py                # MCP and connected agents (4 lessons)
  track9.py                # Building with Claude: engineering practice (6 lessons)
  track10.py               # Salesforce with Claude, optional (2 lessons)
```

---

## Adding or editing lesson content

Each track file exports:
- `LESSONS: dict` — lesson content keyed by `lesson_id` (integer)
- `render_lesson(lesson_id: int) -> bool` — renders the lesson, returns `True` when passed

Minimal lesson entry:

```python
LESSONS = {
    1: {
        "concept": "Markdown rendered above the quiz.",
        "quiz": [
            {
                "question": "Question text",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "correct_index": 1,   # 0-based
                "hint": "Shown after a wrong answer.",
            }
        ],
    }
}
```

For graded challenges, call `utils/challenge.render_graded_challenge()`.
For live sandboxes, call `utils/grading.call_sandbox()` or `call_sandbox_with_search()`.

---

## Diagrams

Diagrams are string constants in `components/diagrams.py`. A lesson shows one through `diagram_id` in `data/curriculum.py`, or through a `[[TOKEN]]` in the lesson text that its track file maps to a diagram. Add the height to `get_diagram_height()`.

SVG uses hardcoded hex values only — no CSS custom properties. Dark mode via `prefers-color-scheme: dark` inside a `<style>` block within the SVG.

---

## API usage

All Haiku calls go through `utils/grading.py`. The API key is read from `st.secrets["ANTHROPIC_API_KEY"]` (Streamlit Cloud) or `ANTHROPIC_API_KEY` environment variable (local). The key is never exposed client-side.

**Model:** `claude-haiku-5-5`, set once in `utils/grading.py`. Check [Anthropic's model deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations) each quarter.

**Lessons marked as calling the API:** 2.4, 3.1, 3.2, 3.5, 3.6, 3.9, 4.2, 4.3, 4.6, 4.8, 5.3, 6.2, 7.5, 8.4, 9.2, 9.3, 9.4, 9.6, 10.2
