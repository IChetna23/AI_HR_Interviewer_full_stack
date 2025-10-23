from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd
import os

app = Flask(__name__, static_folder='frontend/dist')  # adjust if needed
CORS(app)  # allow frontend to access API

# Load questions from CSV
QUESTIONS_CSV = 'HR_Interview_Questions.csv'
df_questions = pd.read_csv(QUESTIONS_CSV)

# List of all jobs
JOBS = df_questions['Job_Title'].unique().tolist()

# Helper: scoring function (basic keyword match)
def score_answer(answer, keywords):
    if not answer or not keywords:
        return 0
    keywords = [k.strip().lower() for k in keywords.split(',')]
    answer_words = answer.lower().split()
    matched = sum(1 for k in keywords if k in answer_words)
    return round(matched / max(len(keywords),1) * 100, 2)

# Dummy Ollama follow-up (replace with your Ollama code)
def generate_followup(prompt):
    # TODO: call Ollama locally
    return "Candidate performed well overall. Keep up the good work!"

# ------------------ API Endpoints ------------------

@app.route("/jobs")
def get_jobs():
    return jsonify({"jobs": JOBS})

@app.route("/questions/<job>")
def get_questions(job):
    questions = df_questions[df_questions['Job_Title'] == job].to_dict(orient='records')
    return jsonify({"questions": questions})

@app.route("/api/submit", methods=['POST'])
def api_submit():
    data = request.get_json()
    candidate = data.get('candidate', 'candidate')
    job = data.get('job')
    answers = data.get('answers', [])

    # score each answer
    qa_list = []
    for item in answers:
        q = item.get('question')
        a = item.get('answer', '')
        keywords = item.get('keywords', '')
        score = score_answer(a, keywords)
        qa_list.append({'Question': q, 'Answer': a, 'Score': score})

    # save report
    report_file = f"reports/{candidate}_{job}.csv"
    os.makedirs('reports', exist_ok=True)
    pd.DataFrame(qa_list).to_csv(report_file, index=False)

    # generate feedback (Ollama)
    overall_prompt = f"Provide a short interview summary for candidate {candidate} applying for {job}. Use the following Q/A with scores: {qa_list}"
    try:
        feedback = generate_followup(overall_prompt)
    except Exception as e:
        feedback = ""

    return jsonify({'report_path': report_file, 'feedback': feedback})

# Serve frontend static
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    else:
        return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(port=5000, debug=True)
