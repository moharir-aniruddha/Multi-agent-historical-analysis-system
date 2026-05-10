import { useState } from "react";

import Header from "./components/Header";
import TopicInput from "./components/TopicInput";
import ReportCard from "./components/ReportCard";
import Loader from "./components/Loader";

import { analyzeHistory } from "./services/api";

function App() {
  const [report, setReport] = useState("");
  const [loading, setLoading] = useState(false);

  const handleAnalyze = async (topic) => {
    try {
      setLoading(true);

      const data = await analyzeHistory(topic);

      setReport(data.report);
    } catch (error) {
      console.error(error);
      alert("Error generating report");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100 px-6 py-10">
      <div className="max-w-5xl mx-auto">

        <Header />

        <TopicInput onAnalyze={handleAnalyze} />

        {loading && <Loader />}

        {!loading && report && (
          <ReportCard report={report} />
        )}

      </div>
    </div>
  );
}

export default App;