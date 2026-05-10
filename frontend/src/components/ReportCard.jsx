const ReportCard = ({ report }) => {
  return (
    <div className="bg-white shadow-lg rounded-2xl p-6 mt-8">
      <h2 className="text-2xl font-semibold mb-4">
        Intelligence Report
      </h2>

      <div className="whitespace-pre-wrap text-gray-700">
        {report}
      </div>
    </div>
  );
};

export default ReportCard;