import ReactMarkdown from "react-markdown";

const ReportCard = ({ report }) => {
  return (
    <div className="bg-white shadow-lg rounded-2xl p-8 mt-8">

      <h2 className="text-3xl font-bold mb-6">
        Intelligence Report
      </h2>

      <div className="prose max-w-none">
        <ReactMarkdown>
          {report}
        </ReactMarkdown>
      </div>

    </div>
  );
};

export default ReportCard;