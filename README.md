1) Install Ollama on your machine and pull a model: e.g., `ollama pull llama3`.
2) Backend:
cd backend
python -m venv venv
source venv/bin/activate # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python generate_dataset.py # to create HR_Interview_Questions.csv or replace with your CSV
python app.py


3) Frontend:
cd frontend
npm install
npm run start


4) Open http://localhost:3000 in a browser that supports Web Speech API (Chrome recommended).


Notes:
- The browser handles TTS/STT (no mic libs needed on server).
- Ollama must be installed and runnable on the machine where backend runs.
- The backend save reports to backend/reports/ as CSV files.
```


---


# Security & deployment tips


- For production, secure the Ollama endpoint and remove direct subprocess access; run Ollama as a service with proper auth if exposed.
- Use HTTPS for frontend/backend communications if deploying.
- Restrict CORS and validate inputs.


---


If you want, I can:
- Expand the CSV to 300 questions and add it to the repo.
- Provide a Dockerfile / docker-compose for the whole stack.
- Convert frontend to a buildable CRA/Vite project instead of Parcel.

