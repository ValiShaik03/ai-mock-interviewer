import streamlit as st


# Keep landing styles active only while this page's marker is rendered.
def show_landing_styles():
    st.markdown(
        """
        <style>
        body:has(.aii-page-root) {
            background: #FAFAF7;
            color: #4C5A56;
            font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        body:has(.aii-page-root) [data-testid="stAppViewContainer"],
        body:has(.aii-page-root) [data-testid="stMain"] {
            background: #FAFAF7;
        }
        body:has(.aii-page-root) [data-testid="stMainBlockContainer"] {
            max-width: 1120px;
            padding: 0 32px 38px;
        }
        body:has(.aii-page-root) [data-testid="stHeader"] {
            display: none;
        }
        body:has(.aii-page-root) .st-key-landing_closing_action button {
            width: auto;
            min-width: 0;
            min-height: 44px;
            height: auto;
            padding: 11px 20px;
            border: 1px solid #0F5C50;
            border-radius: 9px;
            background: #0F5C50 !important;
            color: #FFFFFF !important;
            font-size: 15px;
            font-weight: 650;
            white-space: normal;
        }
        body:has(.aii-page-root) .st-key-landing_hero_actions {
            width: fit-content;
            max-width: 100%;
            margin: 28px 0 0 !important;
        }
        body:has(.aii-page-root) .st-key-landing_hero_actions [data-testid="stHorizontalBlock"] {
            align-items: center;
            flex-wrap: wrap;
            column-gap: 16px !important;
            row-gap: 16px;
            width: fit-content;
            max-width: 100%;
        }
        body:has(.aii-page-root) .st-key-landing_hero_actions [data-testid="column"] {
            flex: 0 0 auto !important;
            width: auto !important;
            min-width: 0;
        }
        body:has(.aii-page-root) .st-key-landing_hero_actions [data-testid="column"] > div,
        body:has(.aii-page-root) .st-key-landing_hero_actions button {
            width: max-content;
            min-width: 0;
            white-space: nowrap;
        }
        body:has(.aii-page-root) .st-key-landing_demo_action button {
            min-height: 64px;
            height: 64px;
            padding: 0 32px;
            border: 1px solid #0F5C50;
            border-radius: 12px;
            background: #0F5C50 !important;
            color: #FFFFFF !important;
            font-size: 16px;
            font-weight: 650;
            white-space: nowrap;
        }
        body:has(.aii-page-root) .st-key-landing_demo_action button:hover {
            border-color: #0B453D;
            background: #0B453D !important;
            color: #FFFFFF !important;
        }
        body:has(.aii-page-root) .st-key-landing_header_action {
            display: flex;
            justify-content: flex-end;
            width: fit-content;
            max-width: 100%;
            margin-left: auto;
        }
        body:has(.aii-page-root) .st-key-landing_header_action [data-testid="stHorizontalBlock"] {
            display: flex;
            align-items: center;
            justify-content: flex-end;
            flex-wrap: wrap;
            gap: 12px !important;
            column-gap: 12px !important;
            width: fit-content;
            max-width: 100%;
        }
        body:has(.aii-page-root) .st-key-landing_header_action [data-testid="column"] {
            flex: 0 0 auto !important;
            width: auto !important;
            min-width: 0;
        }
        body:has(.aii-page-root) .st-key-landing_header_action [data-testid="column"] > div,
        body:has(.aii-page-root) .st-key-landing_header_action button {
            width: max-content;
            min-width: 0;
            white-space: nowrap;
        }
        body:has(.aii-page-root) .st-key-landing_header_login_action button {
            min-height: 44px;
            padding: 10px 16px;
            border: 1px solid #C9D3CE;
            border-radius: 8px;
            background: transparent;
            color: #0F5C50;
            font-size: 14px;
            font-weight: 650;
        }
        body:has(.aii-page-root) .st-key-landing_header_demo_action button {
            min-height: 44px;
            padding: 10px 16px;
            border: 1px solid #0F5C50;
            border-radius: 8px;
            background: #0F5C50;
            color: #FFFFFF;
            font-size: 14px;
            font-weight: 650;
        }
        body:has(.aii-page-root) .st-key-landing_header_login_action button:hover,
        body:has(.aii-page-root) .st-key-landing_header_demo_action button:hover {
            border-color: #0B453D;
            background: #0B453D;
            color: #FFFFFF;
        }
        body:has(.aii-page-root) .st-key-landing_closing_action button:hover {
            border-color: #0B453D;
            background: #0B453D !important;
        }
        body:has(.aii-page-root) .st-key-landing_header_login_action button:focus-visible,
        body:has(.aii-page-root) .st-key-landing_header_demo_action button:focus-visible,
        body:has(.aii-page-root) .st-key-landing_closing_action button:focus-visible,
        body:has(.aii-page-root) .aii-hero-explore:focus-visible,
        body:has(.aii-page-root) a:focus-visible {
            outline: 3px solid #0F5C50;
            outline-offset: 3px;
        }
        body:has(.aii-page-root) a {
            color: #0F5C50;
        }
        .aii-page-root {
            color: #4C5A56;
        }
        body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-header-brand) {
            align-items: center;
            min-height: 72px;
            padding: 10px 24px;
            margin-bottom: 44px;
            border-bottom: 1px solid #DCE3DF;
            background: #FFFFFF;
        }
        .aii-wordmark {
            color: #182321;
            font-size: 18px;
            font-weight: 750;
            letter-spacing: -0.035em;
            white-space: nowrap;
        }
        .aii-header-nav {
            display: flex;
            justify-content: center;
            gap: clamp(14px, 2.2vw, 30px);
            flex-wrap: wrap;
        }
        .aii-header-nav a,
        .aii-footer-nav a {
            color: #4C5A56;
            font-size: 14px;
            font-weight: 550;
            text-decoration: none;
            text-underline-offset: 4px;
        }
        .aii-header-nav a:hover,
        .aii-footer-nav a:hover {
            color: #0F5C50;
            text-decoration: underline;
        }
        .aii-header-nav a:focus-visible,
        .aii-footer-nav a:focus-visible,
        .aii-hero-explore:focus-visible {
            border-radius: 3px;
            outline: 3px solid #0F5C50;
            outline-offset: 4px;
        }
        body:has(.aii-page-root) .st-key-landing_hero_stack {
            width: 100%;
            height: auto !important;
            min-height: 0 !important;
            flex: 0 0 auto !important;
            align-self: flex-start;
        }
        body:has(.aii-page-root) .st-key-landing_hero_stack [data-testid="stVerticalBlock"] {
            height: auto !important;
            min-height: 0 !important;
            gap: 0 !important;
        }
        body:has(.aii-page-root) .st-key-landing_hero_stack [data-testid="stHtml"] {
            margin: 0 !important;
            padding: 0 !important;
        }
        body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-hero-copy) {
            align-items: flex-start;
            gap: clamp(28px, 3.2vw, 44px);
            margin: 0 0 34px;
        }
        body:has(.aii-page-root) .aii-hero-copy {
            display: flex;
            flex-direction: column;
            align-items: flex-start;
            gap: 24px;
            height: auto !important;
            min-height: 0 !important;
            flex: 0 0 auto !important;
            padding: 0;
        }
        .aii-hero-badge {
            display: inline-flex;
            align-items: center;
            gap: 9px;
            margin: 0;
            padding: 8px 14px;
            border: 1px solid #D5D9DE;
            border-radius: 999px;
            background: #FFFFFF;
            color: #4C5A56;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.075em;
            line-height: 1.2;
        }
        .aii-hero-badge-dot {
            width: 9px;
            height: 9px;
            flex: 0 0 9px;
            border-radius: 50%;
            background: #0F5C50;
            box-shadow: 0 0 0 4px #E5F0EC;
        }
        body:has(.aii-page-root) .aii-hero-copy h1 {
            max-width: 720px;
            margin: 0 !important;
            padding: 0 !important;
            height: auto !important;
            min-height: 0 !important;
            flex: 0 0 auto !important;
            color: #111827;
            font-size: clamp(58px, 6.4vw, 72px);
            font-weight: 800;
            letter-spacing: -0.055em;
            line-height: 0.98 !important;
            overflow-wrap: normal;
        }
        .aii-hero-title-line {
            display: block;
            white-space: nowrap;
        }
        .aii-hero-copy h1 .aii-hero-accent {
            color: #0F5C50;
        }
        body:has(.aii-page-root) .aii-hero-copy p {
            max-width: 640px;
            margin: 0 !important;
            padding: 0 !important;
            height: auto !important;
            min-height: 0 !important;
            flex: 0 0 auto !important;
            color: #4C5A56;
            font-size: 19px;
            line-height: 1.6;
        }
        .aii-hero-explore {
            display: inline-flex;
            box-sizing: border-box;
            height: 64px;
            min-height: 64px;
            align-items: center;
            justify-content: center;
            padding: 0 24px;
            border: 1px solid #D5D9DE;
            border-radius: 12px;
            background: #FFFFFF;
            color: #111827 !important;
            font-size: 16px;
            font-weight: 650;
            text-decoration: none !important;
            white-space: nowrap;
            transition: background-color 150ms ease, border-color 150ms ease;
        }
        .aii-hero-explore:hover {
            border-color: #B8C0C8;
            background: #F7F7F6;
            color: #111827 !important;
            text-decoration: none !important;
        }
        body:has(.aii-page-root) .aii-hero-footer {
            margin: 16px 0 0 !important;
            color: #87918D;
            font-size: 14px;
            line-height: 1.5;
        }
        .aii-interview-window {
            height: auto;
            min-height: 0;
            align-self: flex-start;
            overflow: hidden;
            border: 1px solid #DCE3DF;
            border-radius: 16px;
            background: #FFFFFF;
            box-shadow: 0 20px 48px rgba(24, 35, 33, 0.13);
        }
        .aii-window-toolbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            padding: 15px 19px;
            border-bottom: 1px solid #DCE3DF;
            background: #FFFFFF;
        }
        .aii-window-title {
            display: flex;
            align-items: center;
            gap: 10px;
            color: #182321;
            font-size: 14px;
            font-weight: 700;
        }
        .aii-window-title h2 {
            margin: 0;
            color: #182321;
            font-size: 14px;
            font-weight: 700;
        }
        .aii-window-status {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            padding: 5px 8px;
            border: 1px solid #C7DDD4;
            border-radius: 999px;
            background: #DDEFE8;
            color: #0F5C50;
            font-size: 11px;
            font-weight: 750;
        }
        .aii-interview-content {
            padding: 19px;
        }
        .aii-participant-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 12px;
        }
        .aii-participant {
            display: flex;
            min-width: 0;
            min-height: 176px;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 18px 12px 14px;
            border-radius: 11px;
            text-align: center;
        }
        .aii-participant-interviewer {
            background: #0F5C50;
            color: #FFFFFF;
        }
        .aii-participant-candidate {
            border: 1px solid #DCE3DF;
            background: #EDF5F1;
            color: #182321;
        }
        .aii-avatar {
            display: flex;
            width: 72px;
            height: 72px;
            align-items: center;
            justify-content: center;
            margin-bottom: 13px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.14);
        }
        .aii-participant-candidate .aii-avatar {
            background: #FFFFFF;
        }
        .aii-avatar svg {
            width: 48px;
            height: 48px;
            fill: none;
            stroke: currentColor;
            stroke-linecap: round;
            stroke-linejoin: round;
            stroke-width: 1.5;
        }
        .aii-participant-name {
            font-size: 14px;
            font-weight: 700;
            line-height: 1.3;
        }
        .aii-participant-role {
            margin-top: 3px;
            font-size: 11px;
            opacity: 0.78;
        }
        .aii-question-panel {
            margin-top: 14px;
            padding: 14px 15px;
            border: 1px solid #DCE3DF;
            border-radius: 10px;
            background: #FAFAF7;
        }
        .aii-question-label {
            color: #4C5A56;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
        }
        .aii-question-panel h3 {
            margin: 8px 0 0;
            color: #182321;
            font-size: 16px;
            font-weight: 700;
            letter-spacing: -0.025em;
            line-height: 1.45;
            overflow-wrap: anywhere;
        }
        .aii-preview-bottom {
            display: flex;
            align-items: center;
            justify-content: flex-end;
            flex-wrap: wrap;
            gap: 12px;
            margin-top: 14px;
        }
        .aii-example-score {
            flex: 0 0 auto;
            padding: 10px 12px;
            border: 1px solid #DCE3DF;
            border-radius: 9px;
            background: #FFFFFF;
            text-align: right;
        }
        .aii-example-score span {
            display: block;
            color: #4C5A56;
            font-size: 11px;
            font-weight: 650;
        }
        .aii-example-score strong {
            color: #0F5C50;
            font-size: 19px;
            font-weight: 750;
            line-height: 1.25;
        }
        .aii-example-score small {
            color: #4C5A56;
            font-size: 12px;
            font-weight: 600;
        }
        .aii-capability-strip {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            margin: 34px 0 74px;
            border-top: 1px solid #DCE3DF;
            border-bottom: 1px solid #DCE3DF;
        }
        .aii-capability {
            display: flex;
            min-width: 0;
            align-items: center;
            gap: 11px;
            padding: 16px 14px;
            color: #4C5A56;
            font-size: 13px;
            font-weight: 600;
            line-height: 1.4;
        }
        .aii-capability + .aii-capability {
            border-left: 1px solid #DCE3DF;
        }
        .aii-icon {
            display: inline-flex;
            width: 30px;
            height: 30px;
            flex: 0 0 30px;
            align-items: center;
            justify-content: center;
            border-radius: 8px;
            background: #DDEFE8;
            color: #0F5C50;
        }
        .aii-icon svg {
            width: 17px;
            height: 17px;
            fill: none;
            stroke: currentColor;
            stroke-linecap: round;
            stroke-linejoin: round;
            stroke-width: 1.7;
        }
        .aii-why {
            margin: 0 0 72px;
        }
        .aii-section-kicker {
            margin: 0 0 12px;
            color: #0F5C50;
            font-size: 12px;
            font-weight: 750;
            letter-spacing: 0.09em;
            text-transform: uppercase;
        }
        .aii-section-heading {
            max-width: 720px;
            margin: 0 0 28px;
            color: #182321;
            font-size: clamp(30px, 3.6vw, 42px);
            font-weight: 740;
            letter-spacing: -0.04em;
            line-height: 1.12;
        }
        .aii-why-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 34px;
        }
        .aii-why-point {
            padding-top: 15px;
            border-top: 1px solid #DCE3DF;
        }
        .aii-why-point h3 {
            margin: 0 0 8px;
            color: #182321;
            font-size: 17px;
            font-weight: 700;
        }
        .aii-why-point p {
            margin: 0;
            color: #4C5A56;
            font-size: 15px;
            line-height: 1.6;
        }
        .aii-walkthrough-band {
            position: relative;
            isolation: isolate;
            margin: 0 0 74px;
            padding: 62px 0 66px;
        }
        .aii-walkthrough-band::before {
            position: absolute;
            z-index: -1;
            inset-block: 0;
            left: 50%;
            width: 100vw;
            transform: translateX(-50%);
            background: #EEF1EF;
            content: "";
        }
        .aii-walkthrough-band .aii-section-heading {
            margin-bottom: 34px;
        }
        .aii-walkthrough-list {
            position: relative;
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 26px;
            margin: 0;
            padding: 0;
            list-style: none;
        }
        .aii-walkthrough-list::before {
            position: absolute;
            top: 21px;
            right: 16.5%;
            left: 16.5%;
            height: 1px;
            background: #B7C7C0;
            content: "";
        }
        .aii-walkthrough-step {
            position: relative;
            min-width: 0;
        }
        .aii-step-marker {
            display: flex;
            width: 42px;
            height: 42px;
            align-items: center;
            justify-content: center;
            margin-bottom: 17px;
            border: 1px solid #B7C7C0;
            border-radius: 50%;
            background: #DDEFE8;
            color: #0F5C50;
            font-size: 13px;
            font-weight: 750;
            position: relative;
            z-index: 1;
        }
        .aii-step-content h3 {
            margin: 0 0 8px;
            color: #182321;
            font-size: 18px;
            font-weight: 720;
        }
        .aii-step-content > p {
            min-height: 48px;
            margin: 0;
            color: #4C5A56;
            font-size: 14px;
            line-height: 1.6;
        }
        .aii-step-preview {
            margin-top: 17px;
            padding: 14px;
            border: 1px solid #DCE3DF;
            border-radius: 10px;
            background: #FFFFFF;
        }
        .aii-step-preview-title {
            margin: 0 0 10px;
            color: #4C5A56;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
        }
        .aii-mini-row {
            display: flex;
            justify-content: space-between;
            gap: 10px;
            padding: 7px 0;
            border-top: 1px solid #E8ECE9;
            color: #4C5A56;
            font-size: 12px;
            line-height: 1.4;
        }
        .aii-mini-row strong {
            color: #182321;
            font-weight: 650;
            text-align: right;
            overflow-wrap: anywhere;
        }
        .aii-mini-question {
            margin: 0 0 12px;
            color: #182321;
            font-size: 14px;
            font-weight: 650;
            line-height: 1.45;
            overflow-wrap: anywhere;
        }
        .aii-mini-modes {
            display: flex;
            flex-wrap: wrap;
            gap: 8px 14px;
            color: #0F5C50;
            font-size: 12px;
            font-weight: 650;
        }
        .aii-mini-result {
            display: flex;
            justify-content: space-between;
            gap: 12px;
            padding: 8px 0;
            border-top: 1px solid #E8ECE9;
            color: #4C5A56;
            font-size: 12px;
        }
        .aii-mini-result strong {
            color: #0F5C50;
            font-weight: 750;
        }
        .aii-features {
            margin: 0 0 74px;
        }
        .aii-feature-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 16px;
        }
        .aii-feature-card {
            min-width: 0;
            padding: 21px;
            border: 1px solid #DCE3DF;
            border-radius: 12px;
            background: #FFFFFF;
        }
        .aii-feature-icon {
            display: inline-flex;
            width: 34px;
            height: 34px;
            align-items: center;
            justify-content: center;
            margin-bottom: 15px;
            border-radius: 9px;
            background: #DDEFE8;
            color: #0F5C50;
        }
        .aii-feature-icon svg {
            width: 18px;
            height: 18px;
            fill: none;
            stroke: currentColor;
            stroke-linecap: round;
            stroke-linejoin: round;
            stroke-width: 1.7;
        }
        .aii-feature-card h3 {
            margin: 0 0 7px;
            color: #182321;
            font-size: 16px;
            font-weight: 700;
        }
        .aii-feature-card p {
            margin: 0;
            color: #4C5A56;
            font-size: 14px;
            line-height: 1.6;
        }
        body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-results-copy) {
            align-items: center;
            gap: clamp(28px, 5vw, 64px);
            margin-bottom: 74px;
        }
        .aii-results-copy {
            padding: 12px 0;
        }
        .aii-results-copy p {
            max-width: 420px;
            margin: 0;
            color: #4C5A56;
            font-size: 16px;
            line-height: 1.7;
        }
        .aii-result-card {
            padding: 23px;
            border: 1px solid #DCE3DF;
            border-radius: 14px;
            background: #FFFFFF;
        }
        .aii-result-card-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            margin-bottom: 17px;
        }
        .aii-result-card-header strong {
            color: #182321;
            font-size: 15px;
            font-weight: 750;
        }
        .aii-result-card-header span {
            color: #4C5A56;
            font-size: 12px;
        }
        .aii-result-score-row {
            display: grid;
            grid-template-columns: 1fr auto;
            align-items: end;
            gap: 14px;
            padding-bottom: 16px;
            border-bottom: 1px solid #DCE3DF;
        }
        .aii-result-score-label {
            display: block;
            margin-bottom: 4px;
            color: #4C5A56;
            font-size: 12px;
        }
        .aii-result-score {
            color: #0F5C50;
            font-size: 38px;
            font-weight: 760;
            letter-spacing: -0.04em;
            line-height: 1;
        }
        .aii-result-score small {
            color: #4C5A56;
            font-size: 14px;
            font-weight: 600;
            letter-spacing: 0;
        }
        .aii-result-fit {
            color: #182321;
            font-size: 14px;
            font-weight: 700;
            text-align: right;
        }
        .aii-result-feedback {
            padding: 15px 0;
            border-bottom: 1px solid #DCE3DF;
        }
        .aii-result-feedback strong,
        .aii-suggested-project strong {
            display: block;
            margin-bottom: 5px;
            color: #182321;
            font-size: 12px;
            font-weight: 700;
        }
        .aii-result-feedback p,
        .aii-suggested-project p {
            margin: 0;
            color: #4C5A56;
            font-size: 13px;
            line-height: 1.5;
            overflow-wrap: anywhere;
        }
        .aii-skill-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 7px;
            margin: 13px 0;
        }
        .aii-skill-tags span {
            padding: 5px 8px;
            border: 1px solid #DCE3DF;
            border-radius: 6px;
            background: #FAFAF7;
            color: #4C5A56;
            font-size: 11px;
            font-weight: 600;
        }
        .aii-suggested-project {
            padding-top: 13px;
            border-top: 1px solid #DCE3DF;
        }
        body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-closing-copy) {
            position: relative;
            isolation: isolate;
            align-items: center;
            gap: 22px;
            margin: 0 0 30px;
            padding: 30px 32px;
        }
        body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-closing-copy)::before {
            position: absolute;
            z-index: -1;
            inset: 0;
            border-radius: 16px;
            background: #0B453D;
            content: "";
        }
        .aii-closing-copy h2 {
            margin: 0;
            color: #FFFFFF;
            font-size: clamp(23px, 3vw, 31px);
            font-weight: 740;
            letter-spacing: -0.035em;
            line-height: 1.2;
        }
        body:has(.aii-page-root) .st-key-landing_closing_action button {
            border-color: #FFFFFF;
            background: #FFFFFF !important;
            color: #0B453D !important;
        }
        body:has(.aii-page-root) .st-key-landing_closing_action button:hover {
            border-color: #DDEFE8;
            background: #DDEFE8 !important;
        }
        body:has(.aii-page-root) .st-key-landing_closing_action button:focus-visible {
            outline-color: #FFFFFF !important;
        }
        .aii-footer {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 14px 24px;
            padding: 5px 0 8px;
            color: #4C5A56;
            font-size: 13px;
        }
        .aii-footer-brand {
            color: #182321;
            font-size: 15px;
            font-weight: 750;
        }
        .aii-footer-nav {
            display: flex;
            flex-wrap: wrap;
            gap: 10px 19px;
        }
        @media (max-width: 900px) {
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-header-brand) {
                flex-wrap: wrap;
                gap: 8px 12px;
                min-height: 72px;
                margin-bottom: 28px;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-header-brand) > div[data-testid="column"]:has(.aii-header-brand) {
                order: 1;
                flex: 0 0 auto !important;
                min-width: 0;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-header-brand) > div[data-testid="column"]:has(.aii-header-action) {
                order: 2;
                flex: 0 0 auto !important;
                min-width: 0;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-header-brand) > div[data-testid="column"]:has(.aii-header-nav) {
                order: 3;
                flex: 1 0 100% !important;
                min-width: 0;
            }
            .aii-header-nav {
                justify-content: flex-start;
                gap: 12px 22px;
            }
            .aii-feature-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-hero-copy) {
                flex-direction: column;
                align-items: stretch;
                gap: 30px;
                margin-bottom: 0;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-hero-copy) > div[data-testid="column"] {
                flex: 1 1 100% !important;
                width: 100% !important;
                min-width: 0;
            }
            body:has(.aii-page-root) .aii-hero-copy h1 {
                font-size: clamp(54px, 8vw, 64px);
            }
        }
        @media (max-width: 720px) {
            body:has(.aii-page-root) [data-testid="stMainBlockContainer"] {
                padding: 0 20px 28px;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-hero-copy),
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-results-copy),
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-closing-copy) {
                flex-direction: column;
                align-items: stretch;
                gap: 22px;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-hero-copy) > div[data-testid="column"],
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-results-copy) > div[data-testid="column"],
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-closing-copy) > div[data-testid="column"] {
                flex: 1 1 100% !important;
                width: 100% !important;
                min-width: 0;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-hero-copy) {
                gap: 20px;
                margin-bottom: 0;
            }
            body:has(.aii-page-root) .st-key-landing_hero_actions {
                width: 100%;
            }
            body:has(.aii-page-root) .st-key-landing_hero_actions [data-testid="stHorizontalBlock"] {
                align-items: stretch;
                column-gap: 16px !important;
                row-gap: 16px;
            }
            body:has(.aii-page-root) .st-key-landing_hero_actions [data-testid="column"] {
                flex: 0 0 auto !important;
            }
            body:has(.aii-page-root) .st-key-landing_hero_actions [data-testid="column"] > div,
            body:has(.aii-page-root) .st-key-landing_hero_actions button {
                width: max-content;
            }
            body:has(.aii-page-root) .aii-hero-copy h1 {
                font-size: clamp(36px, 9.5vw, 44px);
                line-height: 1.04 !important;
            }
            .aii-hero-title-line {
                display: inline;
                white-space: normal;
            }
            .aii-hero-badge {
                margin: 0;
                padding: 7px 12px;
                font-size: 11px;
            }
            body:has(.aii-page-root) .aii-hero-copy {
                gap: 16px;
            }
            body:has(.aii-page-root) .aii-hero-copy p {
                font-size: 17px;
            }
            .aii-hero-explore {
                height: 58px;
                min-height: 58px;
                padding: 0 18px;
                font-size: 15px;
            }
            body:has(.aii-page-root) .st-key-landing_demo_action button {
                min-height: 58px;
                height: 58px;
                padding: 0 22px;
                font-size: 15px;
            }
            .aii-hero-footer {
                font-size: 13px;
            }
            .aii-interview-content {
                padding: 19px;
            }
            .aii-capability-strip {
                grid-template-columns: repeat(2, minmax(0, 1fr));
                margin: 30px 0 54px;
            }
            .aii-capability:nth-child(odd) {
                border-left: 0;
            }
            .aii-capability:nth-child(n + 3) {
                border-top: 1px solid #DCE3DF;
            }
            .aii-why {
                margin-bottom: 52px;
            }
            .aii-why-grid {
                grid-template-columns: 1fr;
                gap: 18px;
            }
            .aii-walkthrough-band {
                margin-bottom: 54px;
                padding: 46px 0 48px;
            }
            .aii-walkthrough-list {
                grid-template-columns: 1fr;
                gap: 26px;
            }
            .aii-walkthrough-list::before {
                top: 21px;
                right: auto;
                bottom: 21px;
                left: 20px;
                width: 1px;
                height: auto;
            }
            .aii-walkthrough-step {
                display: grid;
                grid-template-columns: 42px minmax(0, 1fr);
                align-items: start;
                gap: 0 16px;
            }
            .aii-step-marker {
                grid-row: 1 / span 2;
                margin: 0;
            }
            .aii-step-content > p {
                min-height: 0;
            }
            .aii-step-preview {
                grid-column: 2;
            }
            .aii-features {
                margin-bottom: 54px;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-results-copy) {
                gap: 20px;
                margin-bottom: 54px;
            }
            .aii-results-copy {
                padding: 0;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-closing-copy) {
                margin-bottom: 24px;
                padding: 25px 22px;
            }
            body:has(.aii-page-root) .st-key-landing_closing_action button {
                width: 100%;
            }
        }
        @media (max-width: 480px) {
            body:has(.aii-page-root) [data-testid="stMainBlockContainer"] {
                padding-right: 16px;
                padding-left: 16px;
            }
            body:has(.aii-page-root) [data-testid="stHorizontalBlock"]:has(.aii-header-brand) {
                margin-bottom: 24px;
            }
            body:has(.aii-page-root) .st-key-landing_header_action [data-testid="stHorizontalBlock"] {
                gap: 12px;
            }
            body:has(.aii-page-root) .st-key-landing_header_action [data-testid="column"] {
                flex: 0 0 auto !important;
            }
            body:has(.aii-page-root) .st-key-landing_header_action [data-testid="column"] > div,
            body:has(.aii-page-root) .st-key-landing_header_action button {
                width: max-content;
            }
            .aii-header-nav {
                gap: 10px 16px;
            }
            .aii-header-nav a {
                font-size: 13px;
            }
            .aii-window-toolbar {
                padding: 13px 14px;
            }
            .aii-interview-content {
                padding: 16px;
            }
            .aii-participant {
                min-height: 150px;
                padding: 14px 8px 12px;
            }
            .aii-avatar {
                width: 62px;
                height: 62px;
            }
            .aii-avatar svg {
                width: 42px;
                height: 42px;
            }
            .aii-preview-bottom {
                align-items: flex-start;
            }
            .aii-capability {
                gap: 8px;
                padding: 13px 8px;
                font-size: 12px;
            }
            .aii-icon {
                width: 27px;
                height: 27px;
                flex-basis: 27px;
            }
            .aii-feature-grid {
                grid-template-columns: 1fr;
            }
            .aii-result-card {
                padding: 17px;
            }
            .aii-result-score-row {
                grid-template-columns: 1fr auto;
                gap: 8px;
            }
            .aii-footer {
                align-items: flex-start;
                flex-direction: column;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )


# Render the wordmark, working section links, and account actions.
def show_header(open_login, open_demo):
    brand_column, navigation_column, action_column = st.columns([1, 3, 1])
    with brand_column:
        st.markdown(
            '<div class="aii-page-root aii-header-brand"><div class="aii-wordmark">AI Interviewer</div></div>',
            unsafe_allow_html=True
        )
    with navigation_column:
        st.markdown(
            """
            <nav class="aii-page-root aii-header-nav" aria-label="Landing page sections">
                <a href="#home">Home</a>
                <a href="#how-it-works">How it works</a>
                <a href="#features">Features</a>
                <a href="#why-ai-interviewer">Why AI Interviewer</a>
            </nav>
            """,
            unsafe_allow_html=True
        )
    with action_column:
        with st.container(key="landing_header_action"):
            login_column, demo_column = st.columns(2)
            with login_column, st.container(key="landing_header_login_action"):
                if st.button(
                    "Log in",
                    key="landing_header_login_button",
                    type="tertiary"
                ):
                    open_login()
            with demo_column, st.container(key="landing_header_demo_action"):
                if st.button(
                    "Try Demo",
                    key="landing_header_demo_button",
                    type="primary"
                ):
                    open_demo()


# Show the main headline and a static video-interview interface.
def show_hero(open_demo):
    copy_column, preview_column = st.columns([58, 42], gap="large")
    with copy_column:
        with st.container(key="landing_hero_stack"):
            st.html(
                """
                <section class="aii-page-root aii-hero-copy" id="home">
                    <div class="aii-hero-badge">
                        <span class="aii-hero-badge-dot" aria-hidden="true"></span>
                        AI-POWERED MOCK INTERVIEWS
                    </div>
                    <h1>
                        <span class="aii-hero-title-line">Your Next </span>
                        <span class="aii-hero-title-line">Opportunity </span>
                        <span class="aii-hero-title-line">Starts With <span class="aii-hero-accent">One </span></span>
                        <span class="aii-hero-title-line"><span class="aii-hero-accent">Interview.</span></span>
                    </h1>
                    <p>Practice smarter, prepare better, and discover what you’re missing. AI Interviewer conducts personalized mock interviews based on your resume and target job role, then delivers actionable feedback to help you become job-ready.</p>
                </section>
                """
            )
            with st.container(key="landing_hero_actions"):
                interview_column, explore_column = st.columns(2)
                with interview_column, st.container(key="landing_demo_action"):
                    if st.button("Start Your Interview →", key="landing_demo_button", type="primary"):
                        open_demo()
                with explore_column:
                    st.markdown(
                        '<a class="aii-hero-explore" href="#how-it-works">Explore How It Works</a>',
                        unsafe_allow_html=True
                    )
            st.markdown(
                '<p class="aii-hero-footer">5-minute AI-powered interviews. Personalized feedback. A clearer path to your dream job.</p>',
                unsafe_allow_html=True
            )


    with preview_column:
        st.markdown(
            """
            <section class="aii-page-root aii-interview-window" aria-label="Static AI interview session preview">
                <div class="aii-window-toolbar">
                    <div class="aii-window-title">
                        <h2>AI Interview Session</h2>
                    </div>
                    <span class="aii-window-status">Preview</span>
                </div>
                <div class="aii-interview-content">
                    <div class="aii-participant-grid">
                        <div class="aii-participant aii-participant-interviewer">
                            <span class="aii-avatar" aria-hidden="true">
                                <svg viewBox="0 0 48 48">
                                    <circle cx="24" cy="17" r="8"/>
                                    <path d="M10 40c1.5-9 7-13 14-13s12.5 4 14 13"/>
                                    <path d="M17 17c0-5 3-8 7-8s7 3 7 8"/>
                                </svg>
                            </span>
                            <span class="aii-participant-name">AI Interviewer</span>
                            <span class="aii-participant-role">Asking the question</span>
                        </div>
                        <div class="aii-participant aii-participant-candidate">
                            <span class="aii-avatar" aria-hidden="true">
                                <svg viewBox="0 0 48 48">
                                    <circle cx="24" cy="17" r="8"/>
                                    <path d="M10 40c1.5-9 7-13 14-13s12.5 4 14 13"/>
                                    <path d="M17 17c0-5 3-8 7-8s7 3 7 8"/>
                                </svg>
                            </span>
                            <span class="aii-participant-name">Candidate</span>
                            <span class="aii-participant-role">Preparing an answer</span>
                        </div>
                    </div>
                    <div class="aii-question-panel">
                        <div class="aii-question-label">Sample question</div>
                        <h3>Tell me about a project you built. What part did you own?</h3>
                    </div>
                    <div class="aii-preview-bottom">
                        <div class="aii-example-score">
                            <span>Example score</span>
                            <strong>80 <small>/ 100</small></strong>
                        </div>
                    </div>
                </div>
            </section>
            """,
            unsafe_allow_html=True
        )


# Summarize real interview capabilities in a compact responsive strip.
def show_feature_strip():
    st.markdown(
        """
        <section class="aii-page-root aii-capability-strip" aria-label="Interview capabilities">
            <div class="aii-capability">
                <span class="aii-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24"><path d="M5 5.5h14v10H9l-4 3v-13Z"/><path d="M8 9h8M8 12h5"/></svg>
                </span>
                <span>Three role-based questions</span>
            </div>
            <div class="aii-capability">
                <span class="aii-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="14" rx="2"/><path d="m10 9 5 3-5 3V9Z"/></svg>
                </span>
                <span>Video or text interviews</span>
            </div>
            <div class="aii-capability">
                <span class="aii-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24"><path d="M5 19V5M5 19h15"/><path d="m8 15 3-4 3 2 5-6"/></svg>
                </span>
                <span>Scores and answer feedback</span>
            </div>
            <div class="aii-capability">
                <span class="aii-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24"><path d="M6 4.5h8l4 4v11H6z"/><path d="M14 4.5v4h4M9 13h6M9 16h6"/></svg>
                </span>
                <span>Resume-fit insights</span>
            </div>
        </section>
        """,
        unsafe_allow_html=True
    )


# Frame the app around practical goals for students.
def show_why_section():
    st.markdown(
        """
        <section class="aii-page-root aii-why" id="why-ai-interviewer">
            <p class="aii-section-kicker">Practice with purpose</p>
            <h2 class="aii-section-heading">Get comfortable explaining what you know.</h2>
            <div class="aii-why-grid">
                <article class="aii-why-point">
                    <h3>Prepare for your target role</h3>
                    <p>Practice questions shaped around the role you’re pursuing and the experience in your résumé.</p>
                </article>
                <article class="aii-why-point">
                    <h3>Talk through your experience</h3>
                    <p>Use project and experience questions to practice describing what you worked on.</p>
                </article>
                <article class="aii-why-point">
                    <h3>Reflect after the interview</h3>
                    <p>Review your answer feedback, resume fit, missing skills, and suggested project.</p>
                </article>
            </div>
        </section>
        """,
        unsafe_allow_html=True
    )


# Explain the existing name, role, résumé, answer, and scorecard sequence.
def show_walkthrough():
    st.markdown(
        """
        <section class="aii-page-root aii-walkthrough-band" id="how-it-works">
            <p class="aii-section-kicker">A simple practice flow</p>
            <h2 class="aii-section-heading">How it works</h2>
            <ol class="aii-walkthrough-list">
                <li class="aii-walkthrough-step">
                    <span class="aii-step-marker">01</span>
                    <div class="aii-step-content">
                        <h3>Set up your interview</h3>
                        <p>Enter your name and target role, then upload a résumé PDF.</p>
                    </div>
                    <div class="aii-step-preview">
                        <div class="aii-step-preview-title">Your setup</div>
                        <div class="aii-mini-row"><span>Name</span><strong>Priya</strong></div>
                        <div class="aii-mini-row"><span>Target role</span><strong>Data Analyst</strong></div>
                        <div class="aii-mini-row"><span>Résumé</span><strong>priya-resume.pdf</strong></div>
                    </div>
                </li>
                <li class="aii-walkthrough-step">
                    <span class="aii-step-marker">02</span>
                    <div class="aii-step-content">
                        <h3>Answer the questions</h3>
                        <p>Choose Video mode or Text mode and respond to three interview questions.</p>
                    </div>
                    <div class="aii-step-preview">
                        <div class="aii-step-preview-title">Question 2 of 3</div>
                        <p class="aii-mini-question">Tell me about a project you built. What part did you own?</p>
                        <div class="aii-mini-modes"><span>Video mode</span><span>Text mode</span></div>
                    </div>
                </li>
                <li class="aii-walkthrough-step">
                    <span class="aii-step-marker">03</span>
                    <div class="aii-step-content">
                        <h3>Review your result</h3>
                        <p>See your interview score, resume fit, answer feedback, and a suggested project.</p>
                    </div>
                    <div class="aii-step-preview">
                        <div class="aii-step-preview-title">Example scorecard</div>
                        <div class="aii-mini-result"><span>Interview score</span><strong>80 / 100</strong></div>
                        <div class="aii-mini-result"><span>Resume fit</span><strong>68%</strong></div>
                    </div>
                </li>
            </ol>
        </section>
        """,
        unsafe_allow_html=True
    )


# Describe six distinct capabilities that the existing app provides.
def show_features():
    st.markdown(
        """
        <section class="aii-page-root aii-features" id="features">
            <p class="aii-section-kicker">Made for practice</p>
            <h2 class="aii-section-heading">What you can do in AI Interviewer.</h2>
            <div class="aii-feature-grid">
                <article class="aii-feature-card">
                    <span class="aii-feature-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24"><path d="M5 5.5h14v10H9l-4 3v-13Z"/><path d="M8 9h8M8 12h5"/></svg>
                    </span>
                    <h3>Get tailored questions</h3>
                    <p>Receive three questions based on your target role and résumé.</p>
                </article>
                <article class="aii-feature-card">
                    <span class="aii-feature-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="14" rx="2"/><path d="m10 9 5 3-5 3V9Z"/></svg>
                    </span>
                    <h3>Practice by video</h3>
                    <p>Speak with the AI video interviewer and answer one question at a time.</p>
                </article>
                <article class="aii-feature-card">
                    <span class="aii-feature-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24"><path d="M5 5.5h14v13H5z"/><path d="M8 9h8M8 12h8M8 15h5"/></svg>
                    </span>
                    <h3>Practice by text</h3>
                    <p>Type responses to the same three questions when you prefer text mode.</p>
                </article>
                <article class="aii-feature-card">
                    <span class="aii-feature-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24"><path d="M5 19V5M5 19h15"/><path d="m8 15 3-4 3 2 5-6"/></svg>
                    </span>
                    <h3>Review each answer</h3>
                    <p>See a score, summary, and points that were missing for each question.</p>
                </article>
                <article class="aii-feature-card">
                    <span class="aii-feature-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24"><path d="M6 4.5h8l4 4v11H6z"/><path d="M14 4.5v4h4M9 13h6M9 16h6"/></svg>
                    </span>
                    <h3>Check resume fit</h3>
                    <p>Review a role-fit percentage and skills not shown in your résumé.</p>
                </article>
                <article class="aii-feature-card">
                    <span class="aii-feature-icon" aria-hidden="true">
                        <svg viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M8.5 14.5A6 6 0 1 1 15.5 14c-.8.6-1.2 1.3-1.4 2h-4.2c-.2-.6-.6-1.1-1.4-1.5Z"/></svg>
                    </span>
                    <h3>Get a project suggestion</h3>
                    <p>See one project idea connected to skills you could add to your résumé.</p>
                </article>
            </div>
        </section>
        """,
        unsafe_allow_html=True
    )


# Show a clearly labeled sample of fields that the app's scorecard returns.
def show_results():
    copy_column, example_column = st.columns([0.9, 1.1])
    with copy_column:
        st.markdown(
            """
            <section class="aii-page-root aii-results-copy">
                <p class="aii-section-kicker">After your practice</p>
                <h2 class="aii-section-heading">See how your practice went.</h2>
                <p>Your scorecard brings together an interview score, resume fit, feedback for each answer, missing skills, and one suggested project.</p>
            </section>
            """,
            unsafe_allow_html=True
        )
    with example_column:
        st.markdown(
            """
            <section class="aii-page-root aii-result-card" aria-label="Example scorecard">
                <div class="aii-result-card-header">
                    <strong>Example result</strong>
                    <span>Illustrative values</span>
                </div>
                <div class="aii-result-score-row">
                    <div>
                        <span class="aii-result-score-label">Interview score</span>
                        <span class="aii-result-score">80 <small>/ 100</small></span>
                    </div>
                    <div class="aii-result-fit">
                        <span class="aii-result-score-label">Resume fit</span>
                        68%
                    </div>
                </div>
                <div class="aii-result-feedback">
                    <strong>Q2 · 7/10 · What you said</strong>
                    <p>Described the project work and explained the part you owned.</p>
                </div>
                <strong class="aii-result-score-label">Example skills missing</strong>
                <div class="aii-skill-tags">
                    <span>SQL</span><span>Data visualization</span>
                </div>
                <div class="aii-suggested-project">
                    <strong>Example suggested project</strong>
                    <p>Build a sales dashboard that summarizes trends from a sample dataset.</p>
                </div>
            </section>
            """,
            unsafe_allow_html=True
        )


# Close with the second native dashboard button.
def show_closing(open_dashboard):
    copy_column, action_column = st.columns([3.5, 1.2])
    with copy_column:
        st.markdown(
            """
            <section class="aii-page-root aii-closing-copy">
                <h2>Ready to practice for your next interview?</h2>
            </section>
            """,
            unsafe_allow_html=True
        )
    with action_column:
        with st.container(key="landing_closing_action"):
            if st.button(
                "Go to dashboard",
                key="landing_closing_dashboard",
                type="primary"
            ):
                open_dashboard()


# Render the quiet footer with working links to landing sections.
def show_footer():
    st.markdown(
        """
        <footer class="aii-page-root aii-footer">
            <span class="aii-footer-brand">AI Interviewer</span>
            <nav class="aii-footer-nav" aria-label="Footer section links">
                <a href="#home">Home</a>
                <a href="#how-it-works">How it works</a>
                <a href="#features">Features</a>
                <a href="#why-ai-interviewer">Why AI Interviewer</a>
            </nav>
        </footer>
        """,
        unsafe_allow_html=True
    )


# Render the complete landing page without touching interview session state.
def show_landing_page(open_dashboard, open_login, open_signup, open_demo):
    show_landing_styles()
    show_header(open_login, open_demo)
    show_hero(open_demo)
    show_feature_strip()
    show_why_section()
    show_walkthrough()
    show_features()
    show_results()
    show_closing(open_dashboard)
    show_footer()
