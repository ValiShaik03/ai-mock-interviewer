import base64
import html
import time
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from utils import read_resume, clean_one_line
from ai_helpers import make_questions, score_interview
from avatar import get_minutes_left, create_interviewer, get_conversation_text
from landing_page import show_landing_page
from auth_pages import show_login_page, show_signup_page


# Configure the page once before drawing any screen.
st.set_page_config(
    page_title="AI Interviewer",
    layout="centered",
    initial_sidebar_state="collapsed"
)
RAHUL_AVATAR = base64.b64encode(
    (Path(__file__).with_name("assets") / "rahul-avatar.svg").read_bytes()
).decode("ascii")


# Start a clean session and run the usage check only once.
def initialize_session():
    if "step" not in st.session_state:
        st.session_state["step"] = "name"
        st.session_state["chat"] = []
        st.session_state["minutes_left"] = get_minutes_left()
        st.session_state["answers"] = ["", "", ""]


# Return the session to the first welcome screen.
def start_over():
    # Clearing every key also clears the browser-tab session memory.
    authenticated_user = st.session_state.get("authenticated_user")
    demo_mode = st.session_state.get("demo_mode", False)
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state["authenticated_user"] = authenticated_user
    st.session_state["demo_mode"] = demo_mode
    st.session_state["view"] = "dashboard"
    st.rerun()


def show_dashboard_styles():
    st.markdown(
        """
        <style>
        body:has(.st-key-dashboard_root) {
            background: #FAFAF7;
            color: #182321;
            font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        body:has(.st-key-dashboard_root) [data-testid="stApp"],
        body:has(.st-key-dashboard_root) [data-testid="stAppViewContainer"],
        body:has(.st-key-dashboard_root) [data-testid="stMain"],
        body:has(.st-key-dashboard_root) [data-testid="stHeader"] {
            background: #FAFAF7;
        }
        body:has(.st-key-dashboard_root) [data-testid="stToolbar"] {
            color: #4C5A56;
        }
        body:has(.st-key-dashboard_root) [data-testid="stMainBlockContainer"] {
            max-width: 1120px;
            padding: 5rem 32px 64px;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root {
            color: #182321;
            font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root h1,
        body:has(.st-key-dashboard_root) .st-key-dashboard_root h2,
        body:has(.st-key-dashboard_root) .st-key-dashboard_root h3 {
            color: #182321;
            letter-spacing: -0.035em;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root p,
        body:has(.st-key-dashboard_root) .st-key-dashboard_root label,
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stCaptionContainer"] {
            color: #4C5A56;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_topbar {
            margin: 0 0 34px;
            padding: 12px 0 16px;
            border-bottom: 1px solid #D5D9DE;
            background: #F7F7F6;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_topbar [data-testid="stHorizontalBlock"] {
            align-items: center;
            gap: 12px;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls {
            display: flex;
            flex-direction: row;
            align-items: center;
            justify-content: flex-end;
            flex-wrap: wrap;
            gap: 12px;
            width: 100%;
            max-width: 100%;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls > [data-testid="stVerticalBlock"] {
            display: flex !important;
            flex-direction: row !important;
            align-items: center;
            justify-content: flex-end;
            flex-wrap: wrap;
            gap: 12px;
            width: 100%;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls [data-testid="stElementContainer"] {
            flex: 0 0 auto !important;
            width: auto !important;
            min-width: 0;
            margin: 0 !important;
        }
        .dashboard-brand {
            color: #1F2937;
            font-size: 23px;
            font-weight: 750;
            letter-spacing: -0.035em;
            line-height: 1.2;
        }
        .dashboard-brand small {
            display: block;
            margin-top: 5px;
            color: #64748B;
            font-size: 12px;
            font-weight: 500;
            letter-spacing: 0.01em;
        }
        .dashboard-account-label {
            display: inline-flex;
            width: fit-content;
            max-width: 100%;
            align-items: center;
            padding: 6px 12px;
            border: 1px solid #D5D9DE;
            border-radius: 999px;
            background: #F7F7F6;
            color: #64748B;
            font-size: 12px;
            font-weight: 600;
            line-height: 1.4;
            text-align: center;
            white-space: nowrap;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls button {
            display: inline-flex !important;
            width: max-content !important;
            min-width: max-content !important;
            max-width: none !important;
            align-items: center;
            justify-content: center;
            overflow: visible !important;
            background: #FFFFFF !important;
            color: #1F2937 !important;
            opacity: 1 !important;
            visibility: visible !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls button p,
        body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls button span,
        body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls button div {
            overflow: visible !important;
            color: inherit !important;
            opacity: 1 !important;
            visibility: visible !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls button:hover {
            border-color: #D5D9DE !important;
            background: #FFFFFF !important;
            color: #1F2937 !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_topbar button,
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stBaseButton-secondary"],
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stBaseButton-primary"] {
            min-height: 42px;
            padding: 9px 16px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 650;
            white-space: nowrap;
            transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_topbar button,
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stBaseButton-secondary"] {
            border: 1px solid #D5D9DE;
            background: #FFFFFF;
            color: #1F2937;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stBaseButton-primary"] {
            border: 1px solid #0F5C50;
            background: #0F5C50;
            color: #FFFFFF;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root button:hover {
            border-color: #0B453D;
            color: #0B453D;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stBaseButton-primary"]:hover {
            background: #0B453D;
            color: #FFFFFF;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stHorizontalBlock"],
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stHorizontalBlock"] {
            align-items: stretch;
            gap: 16px;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="column"],
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="column"] {
            min-width: 0;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stCaptionContainer"] {
            color: #64748B !important;
            font-size: 14px;
            line-height: 1.5;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-primary"],
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"] {
            min-height: 48px;
            border: 1px solid #115E59 !important;
            border-radius: 9px;
            background: #115E59 !important;
            color: #FFFFFF !important;
            font-weight: 650;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-secondary"] {
            min-height: 48px;
            border: 1px solid #D5D9DE !important;
            border-radius: 9px;
            background: #FFFFFF !important;
            color: #1F2937 !important;
            font-weight: 650;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseLinkButton-secondary"] {
            display: inline-flex;
            box-sizing: border-box;
            width: 100%;
            height: 48px;
            min-height: 48px;
            align-items: center;
            justify-content: center;
            border: 1px solid #D5D9DE !important;
            border-radius: 9px !important;
            background: #F1F3F4 !important;
            color: #1F2937 !important;
            font-weight: 650;
            opacity: 1 !important;
            text-decoration: none;
            transition: border-color 150ms ease, background-color 150ms ease, color 150ms ease;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"] {
            box-sizing: border-box;
            width: 100%;
            height: 48px !important;
            min-height: 48px !important;
            border-radius: 9px !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-primary"]:hover,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"]:hover {
            border-color: #0F514D !important;
            background: #0F514D !important;
            color: #FFFFFF !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-secondary"]:hover {
            border-color: #B8C0C8 !important;
            background: #F7F7F6 !important;
            color: #1F2937 !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseLinkButton-secondary"]:hover,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseLinkButton-secondary"]:focus,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseLinkButton-secondary"]:focus-visible {
            border-color: #B8C0C8 !important;
            background: #F1F3F4 !important;
            color: #1F2937 !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options button:focus-visible,
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-primary"]:focus-visible,
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-secondary"]:focus-visible,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls button:focus-visible,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"]:focus-visible,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-secondary"]:focus-visible,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseLinkButton-secondary"]:focus-visible {
            outline: 3px solid #64748B;
            outline-offset: 3px;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-primary"]:disabled,
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-secondary"]:disabled,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"]:disabled,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-secondary"]:disabled,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseLinkButton-secondary"][aria-disabled="true"] {
            border-color: #D5D9DE !important;
            background: #E5E7EB !important;
            color: #64748B !important;
            cursor: not-allowed;
            opacity: 1 !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-primary"] p,
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-primary"] span,
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-primary"] div,
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-secondary"] p,
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-secondary"] span,
        body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stBaseButton-secondary"] div,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"] p,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"] span,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"] div,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseLinkButton-secondary"] *,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-secondary"] p,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-secondary"] span,
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-secondary"] div {
            color: inherit !important;
            opacity: 1 !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-secondary"],
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseButton-primary"],
        body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stBaseLinkButton-secondary"] {
            width: 100%;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"] {
            box-sizing: border-box;
            width: 100%;
            min-height: 48px;
            border: 1px solid #115E59 !important;
            border-radius: 9px !important;
            background: #115E59 !important;
            color: #FFFFFF !important;
            font-weight: 650 !important;
            opacity: 1 !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"]:hover:not(:disabled),
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"]:focus,
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"]:focus-visible {
            border-color: #0F514D !important;
            background: #0F514D !important;
            color: #FFFFFF !important;
            opacity: 1 !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"]:focus-visible {
            outline: 3px solid #64748B;
            outline-offset: 3px;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"]:disabled {
            border-color: #D5D9DE !important;
            background: #E5E7EB !important;
            color: #64748B !important;
            cursor: not-allowed;
            opacity: 1 !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"] p,
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"] span,
        body:has(.st-key-dashboard_root) .st-key-dashboard_text_submit [data-testid="stBaseButton-primary"] div {
            color: inherit !important;
            font-weight: 650 !important;
            opacity: 1 !important;
        }
        .dashboard-chat-row {
            display: grid;
            grid-template-columns: 42px minmax(0, 1fr);
            align-items: start;
            gap: 12px;
            max-width: 860px;
            margin: 0 0 14px;
        }
        .dashboard-chat-row.user {
            grid-template-columns: minmax(0, 1fr) 42px;
            max-width: 760px;
            margin-left: auto;
        }
        .dashboard-chat-avatar {
            display: grid;
            width: 40px;
            height: 40px;
            place-items: center;
            overflow: hidden;
            border: 1px solid #DCE3DF;
            border-radius: 50%;
            background: #E9F3EE;
        }
        .dashboard-chat-avatar img {
            display: block;
            width: 100%;
            height: 100%;
        }
        .dashboard-user-avatar {
            color: #0F5C50;
            font-size: 10px;
            font-weight: 750;
            letter-spacing: 0.02em;
        }
        .dashboard-chat-bubble {
            min-width: 0;
            padding: 16px 18px;
            border: 1px solid #E1E7E3;
            border-radius: 14px;
            background: #FFFFFF;
            box-shadow: 0 6px 20px rgba(24, 35, 33, 0.045);
        }
        .dashboard-chat-row.user .dashboard-chat-bubble {
            background: #F0F6F2;
        }
        .dashboard-chat-text {
            color: #182321;
            font-size: 15px;
            line-height: 1.65;
            overflow-wrap: anywhere;
        }
        .dashboard-speaker {
            margin-bottom: 7px;
            color: #0F5C50;
            font-size: 12px;
            font-weight: 750;
            letter-spacing: 0.04em;
            text-transform: uppercase;
        }
        .dashboard-speaker span {
            margin-left: 7px;
            color: #71807A;
            font-size: 10px;
            font-weight: 650;
        }
        .rahul-typing {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            color: #4C5A56;
            font-size: 14px;
            font-style: italic;
        }
        .rahul-typing-dots {
            display: inline-flex;
            gap: 3px;
        }
        .rahul-typing-dots span {
            width: 5px;
            height: 5px;
            border-radius: 50%;
            background: #0F5C50;
            animation: rahul-typing-pulse 900ms ease-in-out infinite;
        }
        .rahul-typing-dots span:nth-child(2) { animation-delay: 150ms; }
        .rahul-typing-dots span:nth-child(3) { animation-delay: 300ms; }
        @keyframes rahul-typing-pulse {
            0%, 60%, 100% { opacity: 0.35; transform: translateY(0); }
            30% { opacity: 1; transform: translateY(-3px); }
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stTextInputRootElement"],
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stTextAreaRootElement"],
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stFileUploaderDropzone"] {
            border: 1px solid #C9D3CE;
            border-radius: 9px;
            background: #FFFFFF;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root input,
        body:has(.st-key-dashboard_root) .st-key-dashboard_root textarea {
            background: #FFFFFF;
            color: #182321;
            -webkit-text-fill-color: #182321;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stTextInputRootElement"]:focus-within,
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stTextAreaRootElement"]:focus-within {
            border-color: #0F5C50;
            box-shadow: 0 0 0 3px rgba(15, 92, 80, 0.13);
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] {
            padding: 0;
            border: 0 !important;
            background: transparent !important;
            box-shadow: none !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] > div {
            box-sizing: border-box;
            min-height: 58px;
            padding: 5px 7px 5px 14px;
            border: 1px solid #D5D9DE !important;
            border-radius: 12px;
            background: #FFFFFF !important;
            box-shadow: none !important;
            transition: border-color 150ms ease, box-shadow 150ms ease;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] textarea {
            min-height: 44px;
            padding: 12px 56px 12px 0 !important;
            border: 0 !important;
            outline: 0;
            background: transparent !important;
            color: #1F2937 !important;
            font: inherit;
            -webkit-text-fill-color: #1F2937;
            box-shadow: none !important;
            line-height: 1.5;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] textarea::placeholder {
            color: #64748B !important;
            opacity: 1;
            -webkit-text-fill-color: #64748B;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] > div:focus-within {
            border-color: #64748B !important;
            box-shadow: 0 0 0 3px rgba(100, 116, 139, 0.18) !important;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] button {
            display: grid;
            width: 40px;
            min-width: 40px;
            height: 40px;
            place-items: center;
            padding: 0;
            border: 0;
            border-radius: 8px;
            background: #1F2937;
            color: #FFFFFF;
            box-shadow: none;
            transition: background-color 150ms ease, outline-color 150ms ease;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] button:not(:disabled):hover {
            background: #111827;
            color: #FFFFFF;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] button:disabled {
            background: #E5E7EB;
            color: #94A3B8;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] button:focus-visible {
            outline: 3px solid #64748B;
            outline-offset: 2px;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stChatInput"] button svg {
            fill: currentColor;
        }
        body:has(.st-key-dashboard_role_input) [data-testid="stApp"],
        body:has(.st-key-dashboard_role_input) [data-testid="stAppViewContainer"],
        body:has(.st-key-dashboard_role_input) [data-testid="stMain"] {
            background: #F7F7F6;
        }
        body:has(.st-key-dashboard_role_input) .st-key-dashboard_role_input [data-testid="stCaptionContainer"] {
            color: #64748B;
            font-size: 14px;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stMetric"] {
            padding: 18px;
            border: 1px solid #DCE3DF;
            border-radius: 12px;
            background: #FFFFFF;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stExpander"] {
            border-color: #DCE3DF;
            border-radius: 10px;
            background: #FFFFFF;
        }
        body:has(.st-key-dashboard_root) .st-key-dashboard_root [data-testid="stAlert"] {
            border-radius: 10px;
        }
        @media (max-width: 720px) {
            body:has(.st-key-dashboard_root) [data-testid="stMainBlockContainer"] {
                padding: 5rem 18px 42px;
            }
            body:has(.st-key-dashboard_root) .st-key-dashboard_topbar {
                margin-bottom: 26px;
                padding-bottom: 14px;
            }
            body:has(.st-key-dashboard_root) .st-key-dashboard_topbar [data-testid="stHorizontalBlock"] {
                flex-wrap: wrap;
                gap: 12px;
            }
            body:has(.st-key-dashboard_root) .st-key-dashboard_topbar [data-testid="stHorizontalBlock"]:has(.dashboard-brand) > [data-testid="column"] {
                flex: 1 1 100% !important;
                width: 100% !important;
            }
            body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls {
                justify-content: flex-start;
                width: 100%;
            }
            body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls > [data-testid="stVerticalBlock"] {
                justify-content: flex-start;
                gap: 12px;
            }
            body:has(.st-key-dashboard_root) .st-key-dashboard_header_controls button {
                width: max-content;
            }
            body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="stHorizontalBlock"],
            body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="stHorizontalBlock"] {
                flex-direction: column;
                gap: 12px;
            }
            body:has(.st-key-dashboard_root) .st-key-dashboard_mode_options [data-testid="column"],
            body:has(.st-key-dashboard_root) .st-key-dashboard_video_controls [data-testid="column"] {
                flex: 1 1 100% !important;
                width: 100% !important;
            }
            .dashboard-brand { font-size: 22px; }
            .dashboard-account-label {
                text-align: left;
                white-space: normal;
            }
            .dashboard-chat-row {
                grid-template-columns: 34px minmax(0, 1fr);
                gap: 9px;
            }
            .dashboard-chat-row.user {
                grid-template-columns: minmax(0, 1fr) 34px;
            }
            .dashboard-chat-avatar {
                width: 34px;
                height: 34px;
            }
            .dashboard-chat-bubble {
                padding: 14px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def show_dashboard_topbar():
    account = st.session_state.get("authenticated_user")
    if account:
        account_name = html.escape(account.get("name") or account.get("email") or "Account")
        account_label = f"Signed in as {account_name}"
    else:
        account_label = "Guest demo"

    with st.container(key="dashboard_topbar"):
        brand_column, account_column = st.columns([1.2, 2])
        with brand_column:
            st.markdown(
                '<div class="dashboard-brand">AI Interviewer<small>Interview workspace</small></div>',
                unsafe_allow_html=True
            )
        with account_column:
            with st.container(key="dashboard_header_controls"):
                st.markdown(
                    f'<div class="dashboard-account-label">{account_label}</div>',
                    unsafe_allow_html=True
                )
                if st.session_state["step"] != "name":
                    if st.button("Start over", key="dashboard_start_over"):
                        start_over()
                if st.button("Log out", key="dashboard_logout"):
                    logout()


def show_chat():
    for bubble in st.session_state.get("chat", []):
        st.markdown(
            chat_bubble_markup(bubble["who"], bubble["text"]),
            unsafe_allow_html=True
        )


def chat_bubble_markup(who, text, typing=False):
    is_assistant = who == "assistant"
    if is_assistant:
        avatar = (
            f'<div class="dashboard-chat-avatar">'
            f'<img src="data:image/svg+xml;base64,{RAHUL_AVATAR}" alt="Rahul">'
            "</div>"
        )
        speaker = '<div class="dashboard-speaker">Rahul<span>AI Interviewer</span></div>'
        row_class = "assistant"
    else:
        avatar = '<div class="dashboard-chat-avatar dashboard-user-avatar">YOU</div>'
        speaker = '<div class="dashboard-speaker">You</div>'
        row_class = "user"

    if typing:
        content = (
            '<div class="rahul-typing">Rahul is typing...'
            '<span class="rahul-typing-dots"><span></span><span></span><span></span></span>'
            "</div>"
        )
    else:
        content = html.escape(str(text)).replace("\n", "<br>")

    if is_assistant:
        avatar_and_bubble = (
            f'{avatar}<div class="dashboard-chat-bubble">{speaker}'
            f'<div class="dashboard-chat-text">{content}</div></div>'
        )
    else:
        avatar_and_bubble = (
            f'<div class="dashboard-chat-bubble">{speaker}'
            f'<div class="dashboard-chat-text">{content}</div></div>{avatar}'
        )

    return f'<div class="dashboard-chat-row {row_class}">{avatar_and_bubble}</div>'


def show_assistant_message(message_id, text):
    chat = st.session_state.setdefault("chat", [])
    if any(message.get("id") == message_id for message in chat):
        return

    message = st.empty()
    message.markdown(chat_bubble_markup("assistant", "", typing=True), unsafe_allow_html=True)
    time.sleep(1.5)
    message.markdown(chat_bubble_markup("assistant", text), unsafe_allow_html=True)
    chat.append({"who": "assistant", "id": message_id, "text": text})


# Show the title, subtitle and free-minute status used on the top screens.
def show_header():
    st.title("Interview practice")
    st.write("Practise a real interview with Rahul, your AI video interviewer. It takes about 5 minutes.")
    minutes = st.session_state.get("minutes_left")
    if minutes is None:
        st.caption("Free video interview minutes left this month: unknown")
    else:
        st.caption(f"Free video interview minutes left this month: {int(minutes)}")
        if int(minutes) < 2:
            st.warning("The free avatar minutes for this month are used up. You can still practise in Text mode.")


# Route both landing-page dashboard controls to the existing interview flow.
def open_dashboard():
    if not st.session_state.get("authenticated_user") and not st.session_state.get("demo_mode"):
        st.session_state["view"] = "login"
        st.rerun()
    initialize_session()
    st.session_state["view"] = "dashboard"
    st.rerun()


# Open the account login screen without touching interview state.
def open_login():
    st.session_state["view"] = "login"
    st.rerun()


# Open the account creation screen without touching interview state.
def open_signup():
    st.session_state["view"] = "signup"
    st.rerun()


# Return from account screens to the public landing page.
def open_landing():
    st.session_state["view"] = "landing"
    st.rerun()


# Enter the existing interview flow without requiring an account.
def open_demo():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state["authenticated_user"] = None
    st.session_state["demo_mode"] = True
    st.session_state["view"] = "dashboard"
    initialize_session()
    st.rerun()


# Return to the public landing page and remove account access.
def logout():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state["view"] = "landing"
    st.rerun()


# Show the name screen and accept the user's name.
def show_name_screen():
    show_header()
    show_chat()
    show_assistant_message("name_prompt", "Hi, I'm Rahul. What's your name?")

    name = st.chat_input("Type your name and press Enter")
    if name is not None:
        if not name.strip():
            st.error("Please type your name so I know what to call you.")
            return
        name = clean_one_line(name, 40)
        st.session_state["name"] = name
        st.session_state["chat"].append({"who": "user", "text": name})
        st.session_state["step"] = "role"
        st.rerun()


# Show the role screen and save the selected role.
def show_role_screen():
    show_header()
    show_chat()
    name = st.session_state["name"]
    show_assistant_message(
        "role_prompt",
        f"Nice to meet you, {name}! Which role are you applying for?"
    )
    with st.container(key="dashboard_role_input"):
        st.caption("For example: AI Engineer or Software Developer.")
        role = st.chat_input("Enter your target role")
    if role is not None:
        if not role.strip():
            st.error("Please type the role you are applying for.")
            return
        role = clean_one_line(role, 60)
        st.session_state["role"] = role
        st.session_state["chat"].append({"who": "user", "text": role})
        st.session_state["step"] = "resume"
        st.rerun()


# Read the resume and produce exactly three questions.
def show_resume_screen():
    show_header()
    show_chat()
    show_assistant_message(
        "resume_prompt",
        "Great. Please upload your resume as a PDF."
    )

    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"]
    )
    continue_clicked = st.button("Continue", disabled=uploaded is None)

    if continue_clicked:
        try:
            with st.spinner("Reading your resume..."):
                resume_text = read_resume(uploaded)
            st.session_state["resume_text"] = resume_text

            # Save only question-step failures as retry state for this screen.
            with st.spinner("Writing your interview questions..."):
                questions = make_questions(
                    st.session_state["role"],
                    resume_text
                )
            st.session_state["questions"] = questions
            st.session_state["step"] = "choose"
            st.rerun()
        except Exception as e:
            message = str(e)
            if "required API key" in message:
                st.error(message)
            elif "could not write your questions" in message:
                st.error(message)
                st.session_state["question_retry_pending"] = True
            else:
                st.error(message)

    # Retry repeats only Groq question generation and reuses the saved resume text.
    if st.session_state.get("question_retry_pending"):
        if st.button("Try again"):
            try:
                with st.spinner("Writing your interview questions..."):
                    questions = make_questions(
                        st.session_state["role"],
                        st.session_state["resume_text"]
                    )
                st.session_state["questions"] = questions
                st.session_state.pop("question_retry_pending", None)
                st.session_state["step"] = "choose"
                st.rerun()
            except Exception as e:
                st.error(str(e))

    st.caption("Your resume text is sent to an AI service to write your questions. This app does not store it anywhere.")


# Let the user choose video or text mode.
def show_choose_screen():
    show_header()
    show_chat()
    show_assistant_message(
        "questions_ready",
        f"Your 3 questions are ready, {st.session_state['name']}."
    )
    show_assistant_message(
        "mode_choice",
        "How would you like to take the interview?"
    )

    minutes = st.session_state.get("minutes_left")
    video_disabled = isinstance(minutes, (int, float)) and minutes < 2

    with st.container(key="dashboard_mode_options"):
        video_column, text_column = st.columns(2)

        with video_column:
            video_clicked = st.button(
                "Start video interview",
                disabled=video_disabled,
                use_container_width=True,
                type="primary"
            )
            st.caption("Uses up to 2 free avatar minutes. Allow your microphone when the browser asks.")
            if video_disabled:
                st.error("The free avatar minutes for this month are used up. You can still practise in Text mode.")

        with text_column:
            text_clicked = st.button(
                "Use text mode",
                use_container_width=True
            )
            st.caption("Same 3 questions, but you type your answers.")

    if video_clicked:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                agent_id = create_interviewer(
                    st.session_state["name"],
                    st.session_state["role"],
                    st.session_state["questions"]
                )
            st.session_state["agent_id"] = agent_id
            st.session_state["mode"] = "video"
            st.session_state["step"] = "video"
            st.rerun()
        except Exception as e:
            st.error(str(e))

    if text_clicked:
        st.session_state["mode"] = "text"
        st.session_state["step"] = "text"
        st.rerun()


# Embed the Beyond Presence video interviewer.
def show_video_screen():
    name = st.session_state["name"]
    st.header(f"Your interview, {name}")
    st.write(
        "Allow your microphone when your browser asks. The interviewer will greet you and ask 3 short "
        "questions, one at a time. Speak your answer, then wait for the next question. The interview "
        "lasts about 90 seconds and ends by itself after at most 2 minutes."
    )

    agent_id = st.session_state["agent_id"]
    frame_html = (
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>'
    )
    components.html(frame_html, height=620)
    with st.container(key="dashboard_video_controls"):
        fallback_column, completion_column = st.columns(2)
        with fallback_column:
            st.link_button(
                "Open video in a new tab",
                f"https://bey.chat/{agent_id}",
                type="secondary",
                use_container_width=True
            )
        with completion_column:
            if st.button("I finished the interview", use_container_width=True, type="primary"):
                st.session_state["step"] = "scoring"
                st.rerun()


# Collect typed answers for the same three questions.
def show_text_screen():
    st.header(f"Text interview for {st.session_state['role']}")
    st.write("Answer each question in a few sentences.")

    answers = []
    for index, question in enumerate(st.session_state["questions"]):
        st.markdown(f"**Question {index + 1} of 3: {question}**")
        answers.append(
            st.text_area(
                "Type your answer here",
                value=st.session_state["answers"][index],
                height=150,
                label_visibility="collapsed",
                key=f"text_answer_{index}"
            )
        )

    with st.container(key="dashboard_text_submit"):
        if st.button("Submit my answers", use_container_width=True, type="primary"):
            if not any(answer.strip() for answer in answers):
                st.error("Please answer at least one question before submitting.")
                return
            st.session_state["answers"] = [answer.strip() for answer in answers]
            st.session_state["step"] = "scoring"
            st.rerun()


# Fetch a video transcript when needed, then score the interview.
def show_scoring_screen():
    try:
        # Video answers come from Beyond Presence; text answers skip this step.
        if st.session_state["mode"] == "video":
            with st.spinner("Collecting what was said in your interview..."):
                conversation = get_conversation_text(st.session_state["agent_id"])
            st.session_state["conversation_text"] = conversation
        else:
            conversation = "\n".join(
                f"Question {index}: {question} Answer {index}: {answer}"
                for index, (question, answer) in enumerate(
                    zip(st.session_state["questions"], st.session_state["answers"]),
                    1
                )
            )

        # Groq scoring is the final operation before the scorecard.
        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state["role"],
                st.session_state["resume_text"],
                st.session_state["questions"],
                conversation
            )
        st.session_state["result"] = result
        st.session_state["step"] = "scorecard"
        st.rerun()
    except Exception as e:
        message = str(e)
        st.error(message)

        # Transcript failures offer both retry and text fallback.
        if "interview transcript" in message or "didn't hear any answers" in message:
            if st.button("Try again"):
                st.rerun()
            if "didn't hear any answers" in message:
                if st.button("Try the video interview again"):
                    st.session_state["step"] = "choose"
                    st.rerun()
            if st.button("Use text mode"):
                st.session_state["mode"] = "text"
                st.session_state["step"] = "text"
                st.rerun()
            return

        # Scoring and key failures keep the scorecard session data intact.
        if st.button("Try again"):
            st.rerun()


# Render the finished interview scorecard.
def show_scorecard_screen():
    result = st.session_state["result"]
    st.title("Your interview scorecard")
    st.write(f"{st.session_state['name']} · {st.session_state['role']}")

    left, right = st.columns(2)
    with left:
        st.metric("Interview score", f"{result['interview_score']} / 100")
    with right:
        st.metric("Resume fit for this role", f"{result['resume_fit_percent']}%")

    st.subheader("How you did, question by question")
    for index, answer in enumerate(result["answers"], 1):
        with st.expander(
            f"Q{index}: {answer['question']}  ·  {answer['score']}/10"
        ):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for missing in answer["missing"]:
                    st.write(f"- {missing}")
            else:
                st.write("Nothing important was missing.")

    st.subheader("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write(f"- {skill}")

    st.subheader("One project to add to your resume")
    st.info(result["project_idea"])

    if st.button("Start a new interview", use_container_width=True, type="primary"):
        start_over()


# Run the right one-screen function for the saved session step.
def main():
    # New sessions begin on the landing page; dashboard session state is created on entry.
    if "view" not in st.session_state:
        st.session_state["view"] = "landing"
    if st.session_state["view"] == "landing":
        show_landing_page(
            open_dashboard,
            open_login,
            open_signup,
            open_demo
        )
        return
    if st.session_state["view"] == "login":
        show_login_page(open_dashboard, open_signup, open_demo, open_landing)
        return
    if st.session_state["view"] == "signup":
        show_signup_page(open_dashboard, open_login, open_demo, open_landing)
        return

    if not st.session_state.get("authenticated_user") and not st.session_state.get("demo_mode"):
        st.session_state["view"] = "login"
        st.rerun()

    initialize_session()
    with st.container(key="dashboard_root"):
        show_dashboard_styles()
        show_dashboard_topbar()
        step = st.session_state["step"]

        try:
            if step == "name":
                show_name_screen()
            elif step == "role":
                show_role_screen()
            elif step == "resume":
                show_resume_screen()
            elif step == "choose":
                show_choose_screen()
            elif step == "video":
                show_video_screen()
            elif step == "text":
                show_text_screen()
            elif step == "scoring":
                show_scoring_screen()
            elif step == "scorecard":
                show_scorecard_screen()
            else:
                st.session_state["step"] = "name"
                st.rerun()
        except Exception:
            # Unexpected technical errors never reach the user as a traceback.
            st.error("Something went wrong. Please click Start over and try again.")


# Streamlit executes this main block when app.py starts.
if __name__ == "__main__":
    main()
