# AI Email Analyzer (Gemini + Pydantic + Streamlit + PostgreSQL)

An AI-powered web application that analyzes business emails, extracts structured insights using **Google Gemini API** and **Pydantic**, and automatically stores the results in a **PostgreSQL** database—all accessible through a clean **Streamlit** interface.

## Features
- **One-Line Summary:** Generates a concise summary of any email.
- **Sentiment Analysis:** Classifies email tone into `Positive`, `Negative`, or `Neutral`.
- **Urgency Scoring:** Assigns a priority score from `1` (low) to `5` (critical).
- **Action Items Extraction:** Converts requested tasks into a structured list.
- **Guaranteed Structured Output:** Uses **Pydantic** schemas to enforce strict JSON formatting from the LLM.
- **Persistent Storage:** Automatically creates the `email_analyses` table and logs every analyzed email in **PostgreSQL**.
- **Two Modes:** Includes both a **CLI script** (`analyzer.py`) and an **interactive web UI** (`app.py`).

## Tech Stack
- **Python 3**
- **Google Gemini API** (`gemini-3.5-flash-lite`)
- **Pydantic** (Data validation & JSON schema enforcement)
- **Streamlit** (Web interface)
- **PostgreSQL** + `psycopg2-binary` (Relational database)
- **python-dotenv** (Environment variable management)

## Project Structure
```text
email-analyzer-gemini-pydantic/
├── analyzer.py        # CLI version for quick terminal testing
├── app.py             # Streamlit web app with PostgreSQL integration
├── requirements.txt   # Project dependencies
├── .gitignore         # Prevents .env and cache files from being pushed
└── README.md          # Project documentation
```

## Setup & Installation

### 1. Clone the repository
```bash
git clone [https://github.com/YOUR_USERNAME/email-analyzer-gemini-pydantic.git](https://github.com/shereenshaban/email-analyzer-gemini-pydantic.git)
cd email-analyzer-gemini-pydantic
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables
Create a `.env` file in the root directory and add your credentials:
```text
GEMINI_API_KEY=your_gemini_api_key
DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your_postgres_password
```

### 4. Run the application
- **Web App (Streamlit + PostgreSQL):**
  ```bash
  streamlit run app.py
  ```
- **CLI Script:**
  ```bash
  python analyzer.py
  ```

## Example Output
```json
{
  "summary": "European customers are experiencing 500 Internal Server Errors on the checkout page since 9:00 AM.",
  "sentiment": "Negative",
  "urgency": 5,
  "action_items": [
    "Prioritize a hotfix immediately",
    "Update the status page once resolved",
    "Sync at 2:00 PM to review incident logs"
  ]
}
```
