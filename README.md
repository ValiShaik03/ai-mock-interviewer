# AI Interviewer

Practice for a job interview with three questions tailored to your target role and résumé. Type your answers or speak with Rahul, an AI video avatar, then use the scorecard to see where your answers could improve.

**[Try AI Interviewer live](https://resume-mock-interviewer.streamlit.app/)**  

Select **Try Demo** to practice without creating an account.

## How it works

1. Open the app and choose **Try Demo** or sign in.
2. Enter your name and target job role, then upload a text-based résumé PDF.
3. The app extracts the résumé text and uses Groq to generate three interview questions.
4. Choose **Text mode** to type your answers or **Video mode** to answer aloud with Rahul. The app uses the same questions in either mode.
5. Review your interview score, estimated résumé fit, and feedback for each question.

## What the scorecard includes

| Result | What you get |
| --- | --- |
| Interview score | An overall score out of 100 |
| Résumé fit | An AI-generated estimate of how well your résumé matches the target role |
| Per-question feedback | A score out of 10, a summary of your answer, and points you missed |
| Skills and project idea | Skills the résumé could better demonstrate and one project idea to practice them |

The scores are for practice and may vary between sessions.

## Tech stack

| Technology | Role in the app |
| --- | --- |
| Python and Streamlit | Landing page, interview workspace, and session state |
| Groq | Interview-question generation and scorecard feedback |
| Beyond Presence | Video avatar and conversation transcript retrieval |
| pypdf | Text extraction from uploaded résumé PDFs |
| SQLite | Local storage for user accounts |

## Run locally

### 1. Clone and install

```cmd
git clone https://github.com/ValiShaik03/ai-mock-interviewer.git
cd ai-mock-interviewer
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

The activation command above is for Windows Command Prompt. On macOS and Linux, use `source .venv/bin/activate`.

### 2. Configure API keys

Copy [`.env.example`](.env.example) to `.env` in the repository root and fill in your credentials.

| Variable | Used for |
| --- | --- |
| `GROQ_API_KEY` | Required to generate questions and score answers in both modes |
| `BEY_API_KEY` | Required for video interviews, transcript retrieval, and avatar usage checks |

The app also accepts these values through Streamlit secrets. Keep actual keys in your local or deployment configuration.

### 3. Start Streamlit

```cmd
python -m streamlit run app.py
```

Open the local URL printed in your terminal.

## Project structure

| Path | Responsibility |
| --- | --- |
| [`app.py`](app.py) | App entry point, interview flow, and scorecard |
| [`landing_page.py`](landing_page.py) | Landing page and demo entry |
| [`ai_helpers.py`](ai_helpers.py) | Question generation and scorecard normalization |
| [`avatar.py`](avatar.py) | Video interviewer setup, usage checks, and transcript retrieval |
| [`utils.py`](utils.py) | Résumé text extraction and configuration loading |
| [`auth.py`](auth.py) and [`auth_pages.py`](auth_pages.py) | Local account storage, sign-up, and login |
| [`requirements.txt`](requirements.txt) | Python dependencies |

## Troubleshooting

- **The PDF has no readable text.** Upload an unlocked PDF with selectable text. Scanned, image-only PDFs require OCR before uploading.
- **Video will not start.** Confirm the Beyond Presence key is configured, allow microphone access when prompted, and check whether avatar minutes are available. Use the app’s new-tab link if the embed fails to display, or continue in Text mode.
- **The transcript is unavailable.** Try the scorecard again after the conversation ends, or switch to Text mode.

## Data handling

The app reads the résumé PDF in memory and sends up to 6,000 characters of extracted text to Groq for question generation and evaluation. Groq also receives your interview responses for scoring. In video mode, Beyond Presence powers the conversation and provides the transcript used for feedback. The app stores account details in a local SQLite database.

## License

[MIT](LICENSE) · [Mahaboob Vali Shaik](https://github.com/ValiShaik03)
