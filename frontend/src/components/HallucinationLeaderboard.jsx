// OmarBench — by Omar
import React, { useEffect, useState } from "react";
import { motion } from "framer-motion";
import Table from "./Table";
import { getHallucinationLeaderboard } from "../services/api";

export default function HallucinationLeaderboard() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [sortConfig, setSortConfig] = useState({
    key: "accuracy_sort",
    direction: "desc",
  });

  useEffect(() => {
    setLoading(true);
    getHallucinationLeaderboard()
      .then((res) => {
        setData(res.data.map((row, idx) => ({ ...row, index: idx })));
      })
      .finally(() => setLoading(false));
  }, []);

  const columns = [
    {
      header: "Model",
      accessor: "model_name",
      sortable: true,
      cell: (value, row) => {
        const medals = ["🥇", "🥈", "🥉"];
        const medal = medals[row.index] || "";
        return <span className="font-medium text-gray-900">{medal} {value}</span>;
      },
    },
    {
      header: "Factual Hallucination",
      accessor: "factual",
      sortable: false,
      cell: (value) => <span className="font-mono">{value}</span>,
    },
    {
      header: "Abstract Hallucination",
      accessor: "abstract",
      sortable: false,
      cell: (value) => <span className="font-mono">{value}</span>,
    },
    {
      header: "Accuracy",
      accessor: "accuracy_sort",
      sortable: true,
      cell: (_, row) => (
        <div className="flex items-center gap-2">
          <div className="w-24 bg-gray-200 rounded-full h-2">
            <div
              className="bg-gradient-to-r from-fuchsia-500 to-violet-500 h-2 rounded-full"
              style={{ width: `${row.accuracy_sort}%` }}
            />
          </div>
          <span className="font-medium">{row.accuracy}</span>
        </div>
      ),
    },
  ];

  const handleSort = (key) => {
    setSortConfig((prev) => ({
      key,
      direction: prev.key === key && prev.direction === "asc" ? "desc" : "asc",
    }));
  };

  return (
    <motion.section
      id="hallucination-leaderboard"
      className="relative min-h-screen flex items-center justify-center text-gray-800 py-24 overflow-hidden bg-transparent"
      style={{ background: "none" }}
    >
      <div className="relative max-w-5xl mx-auto px-8 z-10 w-full">
        <div className="text-center mb-8">
          <div className="inline-block mb-2 py-1 px-3 border-l-4 border-fuchsia-500 bg-fuchsia-50 rounded-r-md">
            <span className="text-sm font-medium tracking-wider uppercase text-fuchsia-700">
              OmarBench — Hallucination Track
            </span>
          </div>
          <h2 className="text-3xl font-extrabold text-gray-900 mb-1">
            Hallucination Detection Leaderboard
          </h2>
          <p className="text-md text-gray-600 max-w-3xl mx-auto">
            Evaluating how well LLMs detect and avoid factual and abstract hallucinations
          </p>
        </div>

        <div className="bg-white rounded-xl shadow-md overflow-hidden mb-6">
          <div className="px-6 py-4 border-b border-gray-100 flex justify-between items-center">
            <div>
              <h3 className="font-semibold text-gray-800">Model Rankings</h3>
              <p className="text-xs text-gray-500 mt-0.5">Sorted by weighted accuracy across both hallucination types</p>
            </div>
            <span className="text-xs text-purple-500 font-medium">Developed by Omar</span>
          </div>
          <Table
            columns={columns}
            data={data}
            isLoading={loading}
            sortConfig={sortConfig}
            onSort={handleSort}
          />
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
            <h4 className="font-semibold text-gray-700 mb-2 flex items-center gap-2">
              <span className="w-3 h-3 rounded-full bg-fuchsia-400 inline-block" />
              Factual Hallucination
            </h4>
            <p className="text-sm text-gray-500">
              Tests where the model asserts a verifiably false fact as true. Measures grounding and knowledge reliability.
            </p>
          </div>
          <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
            <h4 className="font-semibold text-gray-700 mb-2 flex items-center gap-2">
              <span className="w-3 h-3 rounded-full bg-violet-400 inline-block" />
              Abstract Hallucination
            </h4>
            <p className="text-sm text-gray-500">
              Tests where the model produces plausible but unsupported abstract reasoning. Measures logical faithfulness.
            </p>
          </div>
        </div>
      </div>
    </motion.section>
  );
}
