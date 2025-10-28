import { useState } from "react";
import axios from "axios";

function App() {
  const [query, setQuery] = useState("");
  const [response, setResponse] = useState("");
  const [excelData, setExcelData] = useState<any[][]>([]);

  // 🧩 1️⃣ Function to read selected Excel range
  const handleReadExcel = async () => {
    try {
      await Excel.run(async (context) => {
        const range = context.workbook.getSelectedRange();
        range.load("values");
        await context.sync();
        console.log("Selected range:", range.values);
        setExcelData(range.values);
      });
    } catch (error) {
      console.error("Error reading Excel data:", error);
    }
  };

  // 🧩 2️⃣ Send that data to backend to store in vector DB
  const handleSendToBackend = async () => {
    try {
      const text = excelData.flat().join(" "); // flatten cells into text
      await axios.post("http://localhost:8000/add-doc", { text });
      alert("Excel data added to AI memory!");
    } catch (err) {
      console.error("Error sending data:", err);
    }
  };

  // 🧩 3️⃣ Ask a question using your local AI
  const handleAsk = async () => {
    const res = await axios.post("http://localhost:8000/ask", { query });
    setResponse(res.data.response);
  };

  return (
    <div className="p-4 bg-gray-50 min-h-screen">
      <h1 className="text-2xl font-bold mb-2">FinSight AI</h1>
      <p className="mb-4 text-gray-600">
        Your AI-powered Excel Assistant (Free Version)
      </p>

      <div className="flex gap-2">
        <button
          className="px-3 py-2 bg-green-600 text-white rounded-lg"
          onClick={handleReadExcel}
        >
          Read Excel Range
        </button>
        <button
          className="px-3 py-2 bg-blue-600 text-white rounded-lg"
          onClick={handleSendToBackend}
        >
          Add to AI Memory
        </button>
      </div>

      <textarea
        className="w-full p-2 border rounded-lg mt-4"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Ask a question about your spreadsheet..."
      />
      <button
        className="mt-2 px-4 py-2 bg-purple-600 text-white rounded-lg"
        onClick={handleAsk}
      >
        Ask
      </button>

      <div className="mt-4 bg-white p-3 rounded-lg shadow">
        <strong>Response:</strong>
        <p>{response}</p>
      </div>
    </div>
  );
}

export default App;
