import { useState } from "react";

const TopicInput = ({ onAnalyze }) => {
  const [topic, setTopic] = useState("");

  const handleSubmit = () => {
    if (!topic.trim()) return;

    onAnalyze(topic);
  };

  return (
    <div className="flex gap-4 mt-8">
      <input
        type="text"
        placeholder="Enter historical topic..."
        className="flex-1 border rounded-xl px-4 py-3"
        value={topic}
        onChange={(e) => setTopic(e.target.value)}
      />

      <button
        onClick={handleSubmit}
        className="bg-black text-white px-6 py-3 rounded-xl hover:opacity-90"
      >
        Analyze
      </button>
    </div>
  );
};

export default TopicInput;