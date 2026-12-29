import os
import json
import psycopg2
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


load_dotenv()


class EmailAnalysis(BaseModel):
    summary: str = Field(description="A concise one-line summary of the email")
    sentiment: str = Field(description="Sentiment: Positive, Negative, or Neutral")
    urgency: int = Field(description="Urgency score from 1 (low) to 5 (critical)")
    action_items: list[str] = Field(description="List of specific action items requested in the email")


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "postgres"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD"),
    )


def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS email_analyses (
            id SERIAL PRIMARY KEY,
            email_text TEXT NOT NULL,
            summary TEXT,
            sentiment VARCHAR(20),
            urgency INT,
            action_items JSONB,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    cur.close()
    conn.close()


def save_analysis(email_text: str, result: EmailAnalysis):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO email_analyses (email_text, summary, sentiment, urgency, action_items)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        email_text,
        result.summary,
        result.sentiment,
        result.urgency,
        json.dumps(result.action_items),
    ))
    conn.commit()
    cur.close()
    conn.close()


st.set_page_config(page_title="AI Email Analyzer", page_icon="📧")
st.title("📧 AI Email Analyzer")
st.write("Paste an email below to extract structured insights using Gemini API and save them to PostgreSQL.")


try:
    init_db()
except Exception as e:
    st.error(f"Could not connect to PostgreSQL: {e}")


email_input = st.text_area("Email Content:", height=180, placeholder="Paste the email text here...")

if st.button("Analyze & Save", type="primary"):
    if not email_input.strip():
        st.warning("Please enter an email first.")
    else:
        with st.spinner("Analyzing email..."):
            try:
                client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=f"Analyze the following email and extract the required details:\n{email_input}",
                    config=types.GenerateContentConfig(
                        system_instruction="You are an expert assistant specialized in analyzing business emails accurately.",
                        temperature=0.0,
                        response_mime_type="application/json",
                        response_schema=EmailAnalysis,
                    ),
                )

                
                result = EmailAnalysis.model_validate_json(response.text)

            
                st.success("Analysis completed successfully!")
                col1, col2 = st.columns(2)
                col1.metric("Sentiment", result.sentiment)
                col2.metric("Urgency", f"{result.urgency} / 5")

                st.subheader("Summary")
                st.write(result.summary)

                st.subheader("Action Items")
                for item in result.action_items:
                    st.write(f"- {item}")

            
                save_analysis(email_input, result)
                st.info("Result saved to PostgreSQL successfully.")

            except Exception as e:
                st.error(f"An error occurred: {e}")