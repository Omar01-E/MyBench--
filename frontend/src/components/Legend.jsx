// OmarBench — by Omar
import React, { useEffect, useState } from "react";
import { getLegend } from "../services/api";

export default function Legend() {
  const [legend, setLegend] = useState([]);

  useEffect(() => {
    getLegend().then((res) => setLegend(res.data)).catch(() => {});
  }, []);

  return (
    <div className="flex flex-wrap gap-3 mt-4 text-xs text-gray-500">
      {legend.map((entry) => (
        <span key={entry.code} className="flex items-center gap-1.5">
          <span className="bg-purple-100 text-purple-700 font-mono px-1.5 py-0.5 rounded">{entry.code}</span>
          <span>{entry.meaning}</span>
        </span>
      ))}
    </div>
  );
}
