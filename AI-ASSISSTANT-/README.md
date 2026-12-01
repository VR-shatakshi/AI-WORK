# AI Document Verification Assistant

A Streamlit starter application with account signup/login, PDF/DOCX/TXT extraction,
AI-assisted document review, document Q&A, SQLite report history, and downloadable
Markdown reports.

## Important limitation

This app reviews extracted text for completeness, inconsistencies, missing information,
and potential anomalies. It **does not authenticate documents** and must not be treated
as proof that a certificate, ID, resume, or other document is genuine. Confirm important
claims directly with the issuing organization or an authoritative source.

## 1. Requirements

- Python 3.10 or newer
- An OpenAI API key for AI analysis
- VS Code (recommended)

## 2. Open in VS Code

1. Download and extract the project ZIP.
2. In VS Code, choose **File → Open Folder** and select `AI_Document_Verification`.
3. Open the integrated terminal.

## 3. Create a virtual environment

### Windows PowerShell

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\\Scripts\\activate.bat
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Configure the AI key

Copy `.env.example` to `.env`, then add your API key:

```env
OPENAI_API_KEY=your_real_api_key
OPENAI_MODEL=gpt-4o-mini
```

Never commit `.env` or share your API key. The `.gitignore` file excludes it.

## 6. Run the app

```bash
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`.

Create an account from the **Create account** tab, sign in, then upload a document.

## 7. Git commands (optional)

```bash
git init
git add .
git commit -m "Initial AI document assistant"
```

To push to your own GitHub repository, create an empty repository on GitHub and follow
the commands GitHub displays for connecting the remote and pushing your branch.

## Troubleshooting

- **AI key missing:** confirm `.env` is in the project root and restart Streamlit.
- **No text extracted:** scanned PDFs need OCR; this starter currently extracts embedded PDF text.
- **Package errors:** activate the virtual environment and rerun `pip install -r requirements.txt`.
- **Database reset:** stop Streamlit and delete `document_assistant.db` (this deletes local accounts and reports).

## Security notes before deployment

This is a local development starter, not a production identity-verification service.
Add rate limiting, stronger session/authentication controls, encrypted storage, access
controls, secure secret management, upload malware scanning, retention/deletion controls,
and a production database before exposing it publicly. Avoid uploading sensitive IDs
or confidential documents unless you have permission and appropriate safeguards.
