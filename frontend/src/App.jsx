import { useState } from "react";

function App() {
  const [notes, setNotes] = useState("");
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);
  const [file, setFile] = useState(null);


  return (
    <div className="container">
      <h1>📚 Smart Notes AI</h1>

      <p className="subtitle">
          Generate structured study notes from PDFs using AI.
      </p>

    <input
      type="file"
      accept=".pdf"
      onChange={(e) => setFile(e.target.files[0])}
    />
      <textarea
        placeholder="Paste your notes here..."
        value={notes}
        onChange={(e) => setNotes(e.target.value)}
      />

<div className="button-group">
      <button
  disabled={loading}
  onClick={async () => {
  setLoading(true);
  setSummary("");

  const response = await fetch("http://127.0.0.1:8000/summarize", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      notes: notes,
    }),
  });

  const data = await response.json();

  setSummary(data.summary);
  setLoading(false);
}}
>
  {loading ? "Summarizing..." : "Summarize"}
</button>

<button
  onClick={async () => {
    setLoading(true);
    setSummary("");
    if (!file) {
  alert("Please choose a PDF first.");
  setLoading(false);
  return;
}

    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch("http://127.0.0.1:8000/upload-pdf", {
      method: "POST",
      body: formData,
    });

    const data = await response.json();

    setSummary(data.summary);
    setLoading(false);
  }}
>
  Upload PDF
</button>
</div>



      {summary && (
  <div className="output">
    <h2>📖 AI Generated Study Notes</h2>
    <div style={{ whiteSpace: "pre-line" }}>
      {summary}
    </div>
  </div>
)}
    </div>
  );
}

export default App;