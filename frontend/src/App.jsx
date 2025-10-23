import React, { useEffect, useState } from 'react';
import './styles.css';

export default function App() {
  const [jobs, setJobs] = useState([]);
  const [selectedJob, setSelectedJob] = useState('');
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [status, setStatus] = useState('idle');
  const [candidateName, setCandidateName] = useState('');

  const API_BASE = 'http://localhost:5000'; // Flask backend

  // ---------------- Load Jobs ----------------
  useEffect(() => {
    fetch(`${API_BASE}/jobs`)
      .then(res => res.json())
      .then(data => setJobs(data.jobs || []))
      .catch(err => console.error('Error loading jobs:', err));
  }, []);

  // ---------------- Text-to-Speech ----------------
  const speak = (text) => {
    const synth = window.speechSynthesis;
    const utter = new SpeechSynthesisUtterance(text);
    synth.speak(utter);
  };

  // ---------------- Voice Input ----------------
  const listen = () => {
    return new Promise((resolve, reject) => {
      const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
      recognition.lang = 'en-US';
      recognition.interimResults = false;
      recognition.maxAlternatives = 1;

      recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        resolve(transcript);
      };

      recognition.onerror = (event) => reject(event.error);
      recognition.start();
    });
  };

  // ---------------- Start Interview ----------------
  const handleStartInterview = async () => {
    if (!selectedJob) return alert('Please select a job first.');

    // Fetch questions for selected job
    const res = await fetch(`${API_BASE}/questions/${selectedJob}`);
    const data = await res.json();
    setQuestions(data.questions || []);
    setAnswers([]);
    setCurrentIndex(0);
    setStatus('in_progress');
    speak(`Starting your interview for ${selectedJob}. Let's begin!`);
  };

  // ---------------- Ask Next Question ----------------
  const handleNextQuestion = async () => {
    if (currentIndex >= questions.length) {
      setStatus('completed');
      speak('Interview completed. Please submit your answers.');
      return;
    }

    const question = questions[currentIndex].Question;
    speak(question);

    try {
      const answer = await listen();
      const newAnswers = [...answers];
      newAnswers[currentIndex] = { answer };
      setAnswers(newAnswers);
      setCurrentIndex(currentIndex + 1);
    } catch (err) {
      console.error('Voice input failed:', err);
      alert('Voice input failed. Please type your answer.');
    }
  };

  // ---------------- Submit Interview ----------------
  const handleSubmit = () => {
    const payload = {
      candidate: candidateName || 'Candidate',
      job: selectedJob,
      answers: answers.map((a, i) => ({
        question: questions[i].Question,
        answer: a?.answer || '',
        keywords: questions[i].Ideal_Answer_Keywords
      }))
    };

    fetch(`${API_BASE}/api/submit`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    })
      .then(r => r.json())
      .then(data => {
        speak('Interview complete. Feedback received.');
        alert('Interview complete.\nFeedback:\n' + (data.feedback || 'No feedback'));
        setStatus('done');
      })
      .catch(err => console.error(err));
  };

  // ---------------- Render ----------------
  return (
    <div className="container">
      <h1>AI HR Interviewer</h1>

      <div className="controls">
        <label>Candidate Name:</label>
        <input
          value={candidateName}
          onChange={e => setCandidateName(e.target.value)}
          placeholder="Enter your name"
        />

        <label>Select Job:</label>
        <select
          value={selectedJob}
          onChange={e => setSelectedJob(e.target.value)}
        >
          <option value="">-- Choose job --</option>
          {jobs.map(j => (
            <option key={j} value={j}>{j}</option>
          ))}
        </select>

        <button onClick={handleStartInterview} disabled={!selectedJob || status==='in_progress'}>
          Start Interview
        </button>
      </div>

      <div className="status">
        <p>Status: {status}</p>

        {status === 'in_progress' && currentIndex < questions.length && (
          <div className="question-card">
            <h3>Q{currentIndex + 1}: {questions[currentIndex].Question}</h3>
            <button onClick={handleNextQuestion}>Answer via Voice</button>
            <p>
              <strong>Your Answer:</strong> {answers[currentIndex]?.answer || '---'}
            </p>
          </div>
        )}

        {status === 'completed' && (
          <div>
            <h3>All questions asked.</h3>
            <button onClick={handleSubmit}>Submit Answers</button>
          </div>
        )}

        {status === 'done' && <p>Interview finished. Thank you!</p>}
      </div>

      <footer>
        <small>
          Uses Web Speech API for voice and Ollama locally on the backend.
        </small>
      </footer>
    </div>
  );
}
