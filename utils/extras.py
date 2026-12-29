# utils/extras.py
# Renders the Start here card, hands-on exercises, and Get help box.

import html
import streamlit as st
from data.curriculum import get_lesson
from data.extras import (
    START_HERE, PRACTICE_FILE, HELP_ITEMS, TRY_IT,
)
from utils.session import is_lesson_complete, go_lesson


def _help_config() -> dict:
    """Contacts from the [help] section of Streamlit secrets, if present."""
    try:
        return dict(st.secrets.get("help", {}))
    except Exception:
        return {}


def next_start_here() -> tuple[int, int] | None:
    """First unfinished lesson on the Start here path."""
    return next((p for p in START_HERE if not is_lesson_complete(*p)), None)


def render_start_here() -> None:
    minutes = sum(get_lesson(*p)["time_estimate"] for p in START_HERE)
    done = sum(is_lesson_complete(*p) for p in START_HERE)
    items = "".join(
        f'<div style="font-size:13px;color:#212121;padding:3px 0;">'
        f'<span style="display:inline-block;width:22px;color:#1A6860;font-weight:600;">'
        f'{"✓" if is_lesson_complete(*p) else i}</span>'
        f'{html.escape(get_lesson(*p)["title"])}'
        f'<span style="color:#757575;"> &nbsp;·&nbsp; {p[0]}.{p[1]}</span></div>'
        for i, p in enumerate(START_HERE, 1)
    )
    st.markdown(
        '<div style="border:1px solid #2EA799;border-radius:10px;padding:20px 22px;'
        'margin-bottom:4px;background:#F0FBF9;">'
        '<div style="font-size:17px;font-weight:600;color:#212121;">New to Claude? Start here</div>'
        f'<div style="font-size:13px;color:#757575;margin:3px 0 12px 0;">'
        f'{len(START_HERE)} lessons from across the tracks &nbsp;·&nbsp; ~{minutes} min'
        f' &nbsp;·&nbsp; {done} done</div>{items}</div>',
        unsafe_allow_html=True,
    )
    nxt = next_start_here()
    if nxt is None:
        st.caption("You finished the starting path. Choose any track below.")
    elif st.button("Continue →" if done else "Start here →", key="start_here_btn",
                   type="primary", use_container_width=True):
        go_lesson(*nxt)


def render_start_here_next(track_id: int, lesson_id: int) -> None:
    """After a Start here lesson, offer the next one on the path."""
    nxt = next_start_here()
    if (track_id, lesson_id) in START_HERE and nxt:
        title = get_lesson(*nxt)["title"]
        if st.button(f"Next in Start here: {title} →", key=f"sh_next_{track_id}_{lesson_id}"):
            go_lesson(*nxt)


def render_try_it(track_id: int, lesson_id: int, key: str = "lesson") -> None:
    item = TRY_IT.get((track_id, lesson_id))
    if not item:
        return
    st.markdown("---")
    st.markdown("### Try it in Claude")
    st.caption(f"About {item['minutes']} minutes. Not graded.")
    st.markdown(item["body"])
    if item.get("practice_file"):
        try:
            with open(PRACTICE_FILE, "rb") as f:
                st.download_button(
                    "⬇ Download the practice folder", data=f.read(),
                    file_name="conference-leads-practice.zip", mime="application/zip",
                    key=f"practice_{key}_{track_id}_{lesson_id}",
                )
        except FileNotFoundError:
            st.caption("The practice folder is missing. Please report this.")
    with st.expander("Check your result"):
        st.markdown(item["check"])


def render_sop_link() -> None:
    """Salesforce SOP link for Track 10, from secrets."""
    url = str(_help_config().get("salesforce_sop_url", ""))
    if url.startswith("https://"):
        st.markdown(f"**[Open the Salesforce Connector SOP]({url})**")
    else:
        st.caption("Ask your AI Adoption Lead for the Salesforce Connector SOP.")


def render_help() -> None:
    cfg = _help_config()
    rows = ""
    for key, (question, owner) in HELP_ITEMS.items():
        contact = html.escape(str(cfg.get(key) or ""))
        who = f"{owner} &nbsp;·&nbsp; {contact}" if contact else owner
        rows += (
            '<div style="padding:7px 0;border-top:1px solid #E5E7EB;font-size:13px;">'
            f'<div style="color:#212121;">{question}</div>'
            f'<div style="color:#757575;">{who}</div></div>'
        )
    st.markdown(
        '<div style="border:1px solid #BDBDBD;border-radius:10px;padding:18px 22px;'
        'background:#FAFAFA;margin-top:12px;">'
        '<div style="font-size:16px;font-weight:600;color:#212121;margin-bottom:8px;">Get help</div>'
        f'{rows}</div>',
        unsafe_allow_html=True,
    )
