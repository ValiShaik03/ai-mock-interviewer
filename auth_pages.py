import streamlit as st

from auth import (
    authenticate_account,
    create_account,
    validate_account
)


# Keep authentication pages in the same visual system as the landing page.
def show_auth_styles():
    st.markdown(
        """
        <style>
        body:has(.aii-auth-root) {
            background: #FAFAF7;
            color: #4C5A56;
            font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        body:has(.aii-auth-root) [data-testid="stAppViewContainer"],
        body:has(.aii-auth-root) [data-testid="stMain"] {
            background: #FAFAF7;
        }
        body:has(.aii-auth-root) [data-testid="stHeader"] {
            display: none;
        }
        body:has(.aii-auth-root) [data-testid="stMainBlockContainer"] {
            max-width: 520px;
            padding: 48px 20px;
        }
        .aii-auth-root {
            color: #4C5A56;
        }
        .aii-auth-brand {
            margin-bottom: 26px;
            color: #182321;
            font-size: 20px;
            font-weight: 750;
            letter-spacing: -0.035em;
            text-align: center;
        }
        body:has(.aii-auth-root) .st-key-auth_card {
            padding: 30px;
            border: 1px solid #DCE3DF;
            border-radius: 16px;
            background: #FFFFFF;
            box-shadow: 0 18px 44px rgba(24, 35, 33, 0.08);
        }
        body:has(.aii-auth-root) .st-key-auth_card h1 {
            margin: 0 0 8px;
            color: #182321;
            font-size: 34px;
            font-weight: 760;
            letter-spacing: -0.04em;
            line-height: 1.1;
        }
        body:has(.aii-auth-root) .st-key-auth_card .aii-auth-copy {
            margin: 0 0 24px;
            color: #4C5A56;
            font-size: 15px;
            line-height: 1.55;
        }
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInput"] {
            margin-bottom: 3px;
        }
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInput"] label p {
            color: #182321;
            font-size: 14px;
            font-weight: 650;
        }
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInputRootElement"] {
            border: 1px solid #C9D3CE;
            background: #FFFFFF;
            transition: border-color 150ms ease, box-shadow 150ms ease;
        }
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInputRootElement"]:focus-within {
            border-color: #0F5C50;
            box-shadow: 0 0 0 3px rgba(15, 92, 80, 0.14);
        }
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInputField"] {
            background: #FFFFFF;
            color: #182321;
            -webkit-text-fill-color: #182321;
            caret-color: #0F5C50;
        }
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInputField"]::placeholder {
            color: #71807A;
            opacity: 1;
            -webkit-text-fill-color: #71807A;
        }
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInputField"]:-webkit-autofill,
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInputField"]:-webkit-autofill:hover,
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInputField"]:-webkit-autofill:focus {
            box-shadow: 0 0 0 1000px #FFFFFF inset;
            -webkit-text-fill-color: #182321;
        }
        body:has(.aii-auth-root) .st-key-auth_card [data-testid="stTextInputRootElement"] button {
            color: #4C5A56;
        }
        body:has(.aii-auth-root) .st-key-auth_submit button {
            width: 100%;
            min-height: 46px;
            border: 1px solid #0F5C50;
            border-radius: 8px;
            background: #0F5C50;
            color: #FFFFFF;
            font-weight: 650;
        }
        body:has(.aii-auth-root) .st-key-auth_submit button:hover {
            border-color: #0B453D;
            background: #0B453D;
        }
        body:has(.aii-auth-root) .st-key-auth_switch,
        body:has(.aii-auth-root) .st-key-auth_secondary_actions {
            margin-top: 10px;
        }
        body:has(.aii-auth-root) .st-key-auth_secondary_actions [data-testid="stHorizontalBlock"] {
            gap: 8px;
        }
        body:has(.aii-auth-root) .st-key-auth_switch button,
        body:has(.aii-auth-root) .st-key-auth_secondary_actions button {
            min-height: 38px;
            border: 0;
            background: transparent;
            color: #4C5A56;
            font-size: 14px;
            font-weight: 600;
        }
        body:has(.aii-auth-root) .st-key-auth_switch button:hover,
        body:has(.aii-auth-root) .st-key-auth_secondary_actions button:hover {
            background: #DDEFE8;
            color: #0B453D;
        }
        body:has(.aii-auth-root) .st-key-auth_card button:focus-visible,
        body:has(.aii-auth-root) .st-key-auth_card input:focus-visible {
            outline: 3px solid #0F5C50;
            outline-offset: 2px;
        }
        @media (max-width: 480px) {
            body:has(.aii-auth-root) [data-testid="stMainBlockContainer"] {
                padding: 28px 16px;
            }
            body:has(.aii-auth-root) .st-key-auth_card {
                padding: 22px 18px;
                border-radius: 12px;
            }
            body:has(.aii-auth-root) .st-key-auth_card h1 {
                font-size: 30px;
            }
            body:has(.aii-auth-root) .st-key-auth_secondary_actions {
                width: 100%;
            }
            body:has(.aii-auth-root) .st-key-auth_secondary_actions [data-testid="stHorizontalBlock"] {
                flex-direction: column;
            }
            body:has(.aii-auth-root) .st-key-auth_secondary_actions [data-testid="column"],
            body:has(.aii-auth-root) .st-key-auth_secondary_actions button {
                width: 100%;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )


# Render the account creation form inside one real Streamlit card container.
def show_signup_page(open_dashboard, open_login, open_demo, open_landing):
    show_auth_styles()
    st.markdown(
        '<div class="aii-auth-root aii-auth-brand">AI Interviewer</div>',
        unsafe_allow_html=True
    )

    with st.container(key="auth_card"):
        st.markdown(
            """
            <h1>Create your account</h1>
            <p class="aii-auth-copy">Save your account details and start a focused interview practice session.</p>
            """,
            unsafe_allow_html=True
        )
        with st.form("signup_form"):
            name = st.text_input("Full name", placeholder="Your name", max_chars=80)
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input(
                "Password",
                placeholder="At least 8 characters",
                type="password"
            )
            confirm_password = st.text_input(
                "Confirm password",
                placeholder="Re-enter your password",
                type="password"
            )
            with st.container(key="auth_submit"):
                submitted = st.form_submit_button(
                    "Create account",
                    key="signup_submit",
                    type="primary"
                )

        if submitted:
            error = validate_account(name, email, password, confirm_password)
            if error:
                st.error(error)
            else:
                try:
                    account = create_account(name, email, password)
                    st.session_state["authenticated_user"] = account
                    st.session_state["demo_mode"] = False
                    open_dashboard()
                except ValueError as error:
                    st.error(str(error))
                except Exception:
                    st.error("We could not create your account. Please try again.")

        with st.container(key="auth_switch"):
            if st.button(
                "Already have an account? Log in",
                key="signup_to_login"
            ):
                open_login()

        with st.container(key="auth_secondary_actions"):
            demo_column, home_column = st.columns(2)
            with demo_column:
                if st.button(
                    "Try demo without an account",
                    key="signup_demo"
                ):
                    open_demo()
            with home_column:
                if st.button("Back to home", key="signup_home"):
                    open_landing()


# Render the login form inside one real Streamlit card container.
def show_login_page(open_dashboard, open_signup, open_demo, open_landing):
    show_auth_styles()
    st.markdown(
        '<div class="aii-auth-root aii-auth-brand">AI Interviewer</div>',
        unsafe_allow_html=True
    )

    with st.container(key="auth_card"):
        st.markdown(
            """
            <h1>Welcome back</h1>
            <p class="aii-auth-copy">Log in with your account to continue your interview practice.</p>
            """,
            unsafe_allow_html=True
        )
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input(
                "Password",
                placeholder="Your password",
                type="password"
            )
            with st.container(key="auth_submit"):
                submitted = st.form_submit_button(
                    "Log in",
                    key="login_submit",
                    type="primary"
                )

        if submitted:
            try:
                account = authenticate_account(email, password)
                if account is None:
                    st.error("The email or password is incorrect.")
                else:
                    st.session_state["authenticated_user"] = account
                    st.session_state["demo_mode"] = False
                    open_dashboard()
            except Exception:
                st.error("We could not log you in. Please try again.")

        with st.container(key="auth_switch"):
            if st.button(
                "New here? Create an account",
                key="login_to_signup"
            ):
                open_signup()

        with st.container(key="auth_secondary_actions"):
            demo_column, home_column = st.columns(2)
            with demo_column:
                if st.button(
                    "Try demo without an account",
                    key="login_demo"
                ):
                    open_demo()
            with home_column:
                if st.button("Back to home", key="login_home"):
                    open_landing()
