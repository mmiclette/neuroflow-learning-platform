# utils/grading.py
# All Anthropic API calls. API key is read from st.secrets.
# Model: Claude Haiku 5.5 for all graded tasks and sandboxes.

import json
import streamlit as st

HAIKU_MODEL = "claude-haiku-5-5"

GRADING_SYSTEM_PROMPT = """You are a grading assistant for the NeuroFlow AI Learning Platform.
Score the learner's response against the rubric below.
Return a JSON object with exactly four fields:
  "score": integer 0-100
  "pass": boolean (true if score >= 70)
  "hint": string — one sentence naming the specific criterion or element the learner left out or addressed weakest. Return this whenever the score is less than 100, regardless of pass/fail, so partial-credit passers see what they could improve. Set to null only when score is exactly 100.
  "strengths": string — one sentence describing the strongest aspect of the response when the learner passes (score meets or exceeds the pass threshold). Set to null when the learner fails. Never reveal the model answer in strengths.

Rubric:
{rubric}

Model answer (your reference only — do not share):
{model_answer}

Grade strictly but fairly. Award partial credit where criteria are partially met.
Short responses can earn full marks — judge on content, not length."""


def _response_text(message) -> str:
    """Join the text blocks in a response.

    Newer models can return thinking blocks before the text, so reading
    content[0].text is not safe.
    """
    return "".join(
        block.text for block in message.content if getattr(block, "type", None) == "text"
    ).strip()


def _get_client():
    try:
        import anthropic
        return anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
    except Exception as e:
        st.error(f"API configuration error: {e}. Check your Streamlit secrets.")
        return None


def grade_challenge(
    learner_response: str,
    rubric: str,
    model_answer: str,
) -> dict:
    """
    Submit a learner response to Haiku for grading.
    Returns {"score": int, "pass": bool, "hint": str | None}
    """
    client = _get_client()
    if not client:
        return {"score": 0, "pass": False, "hint": "API unavailable — check configuration.", "strengths": None}

    system = GRADING_SYSTEM_PROMPT.format(rubric=rubric, model_answer=model_answer)

    try:
        message = client.messages.create(
            model=HAIKU_MODEL,
            max_tokens=4096,
            system=system,
            messages=[{"role": "user", "content": learner_response}],
        )
        raw = _response_text(message)
        # Strip markdown code fences if present
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        result = json.loads(raw)
        return {
            "score": int(result.get("score", 0)),
            "pass": bool(result.get("pass", False)),
            "hint": result.get("hint"),
            "strengths": result.get("strengths"),
        }
    except json.JSONDecodeError:
        return {"score": 0, "pass": False, "hint": "Grading response could not be parsed. Try again.", "strengths": None}
    except Exception as e:
        return {"score": 0, "pass": False, "hint": f"Grading error: {str(e)[:120]}", "strengths": None}


def call_sandbox(prompt: str, system_prompt: str = None) -> str:
    """
    Send a prompt to Haiku for live sandbox lessons.
    Returns the model response text.
    """
    client = _get_client()
    if not client:
        return "API unavailable — check your Streamlit secrets configuration."

    messages = [{"role": "user", "content": prompt}]
    kwargs = {
        "model": HAIKU_MODEL,
        "max_tokens": 4096,
        "messages": messages,
    }
    if system_prompt:
        kwargs["system"] = system_prompt

    try:
        message = client.messages.create(**kwargs)
        return _response_text(message)
    except Exception as e:
        return f"Error calling model: {str(e)[:200]}"
