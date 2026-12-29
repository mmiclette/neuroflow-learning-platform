# utils/field_challenge.py
# Graded challenge with several short labeled fields (Tracks 8 and 9).
# Moved out of track8.py so more than one track can use it.

import streamlit as st
from utils.session import complete_lesson
from utils.grading import grade_challenge


def render_field_challenge(
    track_id: int,
    lesson_id: int,
    ch: dict,
) -> bool:
    state_key = f"challenge_{track_id}_{lesson_id}"

    if state_key not in st.session_state:
        st.session_state[state_key] = {
            "attempts": 0,
            "passed": False,
            "completed": False,
            "last_result": None,
        }
    cs = st.session_state[state_key]

    st.markdown("---")
    st.markdown("### Challenge")
    st.markdown(ch["scenario"])

    if ch.get("log"):
        st.code(ch["log"], language="text")
        st.markdown(ch["instruction"])

    # Already finished
    if cs["passed"] or cs["completed"]:
        if cs["last_result"]:
            r = cs["last_result"]
            if r.get("pass"):
                attempt_word = "attempt" if cs["attempts"] == 1 else "attempts"
                st.success(
                    f"✓ Passed — score {r['score']}/100 "
                    f"({cs['attempts']} {attempt_word})"
                )
                if r.get("strengths"):
                    st.markdown(
                        f'<div style="background:#EAF3DE;border-left:3px solid #3B6D11;'
                        f'border-radius:4px;padding:10px 14px;margin:8px 0;">'
                        f'<span style="color:#3B6D11;font-weight:500;">What worked:</span> '
                        f'<span style="color:#212121;">{r["strengths"]}</span></div>',
                        unsafe_allow_html=True,
                    )
                if r.get("hint") and r["score"] < 100:
                    st.markdown(
                        f'<div style="background:#EBF3FA;border-left:3px solid #478FCC;'
                        f'border-radius:4px;padding:10px 14px;margin:8px 0;">'
                        f'<span style="color:#478FCC;font-weight:500;">What would earn full marks:</span> '
                        f'<span style="color:#212121;">{r["hint"]}</span></div>',
                        unsafe_allow_html=True,
                    )
                with st.expander("Compare with full-credit example"):
                    st.markdown(f"```\n{ch['model_answer']}\n```")
            else:
                st.info("Review the full-credit example below, then move to the next lesson.")
                st.markdown(
                    f'<div style="background:#EBF3FA;border-left:3px solid #478FCC;'
                    f'border-radius:4px;padding:10px 14px;margin:8px 0 4px;">'
                    f'<span style="color:#478FCC;font-weight:500;">Full-credit example:</span></div>',
                    unsafe_allow_html=True,
                )
                st.markdown(f"```\n{ch['model_answer']}\n```")
        return True

    # Attempt counter
    if cs["attempts"] > 0:
        attempt_word = "attempt" if cs["attempts"] == 1 else "attempts"
        st.caption(f"{cs['attempts']} of 3 {attempt_word} used")

    # Show hint from last failure
    if cs["last_result"] and not cs["last_result"].get("pass"):
        hint_idx = min(cs["attempts"] - 1, len(ch["hints"]) - 1)
        if hint_idx >= 0:
            st.markdown(
                f'<div style="background:#EBF3FA;border-left:3px solid #478FCC;'
                f'border-radius:4px;padding:10px 14px;margin:8px 0;">'
                f'<span style="color:#478FCC;font-weight:500;">Hint:</span> '
                f'<span style="color:#212121;">{ch["hints"][hint_idx]}</span></div>',
                unsafe_allow_html=True,
            )

    # Four labeled input fields
    field_keys = [f"{state_key}_f{i}" for i in range(4)]
    field_values = []
    for i, (label, placeholder) in enumerate(zip(ch["labels"], ch["placeholders"])):
        val = st.text_input(
            label, key=field_keys[i],
            placeholder=placeholder,
            max_chars=400,
        )
        field_values.append(val)

    col1, _ = st.columns([1, 5])
    with col1:
        submit = st.button("Submit", key=f"{state_key}_submit", type="primary")

    if submit:
        if not any(v.strip() for v in field_values):
            st.warning("Fill in at least one field before submitting.")
            return False

        combined = "\n".join(
            f"{label}: {value.strip()}"
            for label, value in zip(ch["labels"], field_values)
            if value.strip()
        )

        with st.spinner("Grading…"):
            result = grade_challenge(combined, ch["rubric"], ch["model_answer"])

        cs["attempts"] += 1
        cs["last_result"] = result

        if result["pass"]:
            cs["passed"] = True
            cs["completed"] = True
            complete_lesson(track_id, lesson_id)
            st.rerun()
        elif cs["attempts"] >= 3:
            cs["completed"] = True
            complete_lesson(track_id, lesson_id)
            st.rerun()
        else:
            st.rerun()

    return False
