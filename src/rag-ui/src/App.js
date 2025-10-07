// import logo from './logo.svg';
// import './App.css';

// function App() {
//   return (
//     <div className="App">
//       <header className="App-header">
//         <img src={logo} className="App-logo" alt="logo" />
//         <p>
//           Edit <code>src/App.js</code> and save to reload.
//         </p>
//         <a
//           className="App-link"
//           href="https://reactjs.org"
//           target="_blank"
//           rel="noopener noreferrer"
//         >
//           Learn React
//         </a>
//       </header>
//     </div>
//   );
// }

// export default App;
import React, { useState } from "react";
import axios from "axios";
import "./App.css"; // We'll style it here

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {
    setLoading(true);
    setAnswer(""); // Clear previous answer
    try {
      const res = await axios.post("http://localhost:8000/ask", {
        question,
        pdf_path: "src/let-us-python-by-yashavant-kanetkar.pdf",
      });
      setAnswer(res.data.answer);
    } catch (err) {
      setAnswer("❌ Error fetching answer. Check backend logs.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h1>📘 Yogesh Python Knowledgebase</h1>
      <div className="card">
        <input
          type="text"
          placeholder="Type your question here..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          className="input"
        />
        <button
          onClick={handleAsk}
          disabled={loading || !question}
          className="button"
        >
          {loading ? "Thinking..." : "Ask"}
        </button>
        <div className="response">
          {loading && (
            <div className="loader">
              <span className="dot"></span>
              <span className="dot"></span>
              <span className="dot"></span>
              <p className="loading-text">Generating answer...</p>
            </div>
          )}
          {!loading && answer && (
            <div className="answer-box">
              <h3>🧠 Answer:</h3>
              <p>{answer}</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
