import pandas as pd
from datetime import datetime
from pathlib import Path

from typer import prompt
from ollama_agent import ollama_generate


DATA_FILE = Path(__file__).parent / "HR_Interview_Questions.csv"
REPORTS_DIR = Path(__file__).parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)




def load_questions():
 df = pd.read_csv(DATA_FILE)
 return df




def get_jobs():
 df = load_questions()
 return sorted(df['Job_Title'].unique().tolist())




def get_questions_for_job(job_title):
 df = load_questions()
 q = df[df['Job_Title'] == job_title][['Question', 'Ideal_Answer_Keywords']]
 return q.to_dict(orient='records')




def score_answer(answer, keywords_csv):
# Basic keyword-match scoring: count keyword occurrences
 if not isinstance(keywords_csv, str) or not keywords_csv:
  return 0
 keywords = [k.strip().lower() for k in keywords_csv.split(',') if k.strip()]
 ans_l = answer.lower() if isinstance(answer, str) else ''
 matches = sum(1 for k in keywords if k in ans_l)
 return round(matches / max(1, len(keywords)) * 100)




def save_report(candidate_name, job_title, qa_list):
# qa_list: list of dicts: {Question, Answer, Score}
 now = datetime.now().strftime('%Y%m%d_%H%M%S')
 filename = REPORTS_DIR / f"{candidate_name}_{job_title}_{now}.csv"
 df = pd.DataFrame(qa_list)
 df.to_csv(filename, index=False)
 return str(filename)




def generate_followup(answer):
# Use Ollama to generate a brief follow-up question or feedback
 prompt = (
"You are an HR interviewer assistant. Provide a short (1-2 sentence) constructive feedback or a follow-up question "
f"based on the candidate's answer: '{answer}'. Keep it concise."
)
 out = ollama_generate(prompt)
 return out