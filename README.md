# AI Ticket Resolution System

An AI-assisted support-ticket analysis app with a Flask upload interface, ticket classification and recommendations, and a Streamlit analytics dashboard.

## Features

- Extracts text from PDF, TXT, and CSV ticket files
- Predicts ticket category, priority, and tags, and suggests a resolution
- Recommends knowledge-base articles and finds similar tickets
- Collects feedback and tracks knowledge-base content gaps
- Provides an analytics dashboard for feedback, gaps, and knowledge-base data
- Protects admin pages, APIs, and downloads with HTTP Basic Authentication

## Technology

- **Backend:** Python, Flask, pandas
- **Classification and similarity:** OpenAI API integration, scikit-learn
- **Dashboard:** Streamlit, Plotly, Matplotlib, WordCloud
- **File processing:** PyPDF2

## Run locally

Requirements: Python 3.10 or newer.

```bash
git clone https://github.com/Dimpi79/AI-Ticket_Resolution_System.git
cd AI-Ticket_Resolution_System
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies and configure local environment variables:

```bash
pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell, use `Copy-Item .env.example .env` instead of `cp`. Edit `.env` and replace the example values with your own unique admin username and a strong password. Add an OpenAI API key if you use the hosted LLM features. Never commit `.env` or share its contents.

Start the Flask app:

```bash
python app.py
```

Open <http://localhost:5000>. Start the analytics dashboard in a second terminal, with the same virtual environment active:

```bash
streamlit run dashboard.py
```

The admin page is at <http://localhost:5000/admin>. It uses the `ADMIN_USER` and `ADMIN_PASS` values from your environment.

## Deployment and admin credentials

Admin credentials have **no source-code defaults**. Configure `ADMIN_USER` and `ADMIN_PASS` as environment variables in the deployment platform before using admin routes. If either is missing, admin routes return `503` rather than accepting a fallback credential.

The repository previously contained a demo admin password. If it was used on a deployed instance, change the deployment's admin environment variables to new, unique values and redeploy immediately. Editing this repository or README alone does **not** rotate credentials on an already-running service. Do not publish production credentials in a README, source file, screenshot, or issue.

## API overview

- `POST /analyze` — analyze an uploaded ticket
- `POST /feedback` — save ticket feedback
- `GET /admin/api/feedback` — retrieve feedback (authentication required)
- `GET /admin/api/gaps` — retrieve content gaps (authentication required)
- `GET /admin/api/knowledge_base` — retrieve knowledge-base articles (authentication required)

## Repository layout

```text
app.py                 Flask app and routes
dashboard.py           Streamlit analytics dashboard
llm_classifier.py      Classification and recommendation helpers
similarity.py          Similar-ticket and knowledge-base matching
templates/             Flask HTML templates
static/                Frontend JavaScript and CSS
requirements.txt       Python dependencies
Procfile               Gunicorn deployment command
```

## Screenshots

![Analytics dashboard](https://github.com/user-attachments/assets/71477b52-678d-4a32-8507-a54e422eca39)

![Ticket analysis interface](https://github.com/user-attachments/assets/5f4b65ee-6243-4c02-8e6f-3697ad3314d9)

![Admin panel](https://github.com/user-attachments/assets/fdaa80ed-8772-4726-81c5-febaebbec3b1)

## License

MIT. See [LICENSE](LICENSE).
