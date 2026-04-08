// OmarBench — by Omar
import React, { useEffect, useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import Table from "./Table";
import {
  getTaskOptions,
  getLevelOptions,
  getDetailedResults,
  getLeaderboard,
  getModelDetails,
  getLegend,
} from "../services/api";

export default function Leaderboard() {
  const [detailed, setDetailed] = useState([]);
  const [detailedCols, setDetailedCols] = useState([]);
  const [showFull, setShowFull] = useState(false);
  const [showFilters, setShowFilters] = useState(false);
  const [isLoading, setIsLoading] = useState(true);
  const [filterData, setFilterData] = useState([]);
  const [taskOptions, setTaskOptions] = useState([]);
  const [levelOptions, setLevelOptions] = useState([]);
  const [filters, setFilters] = useState({ task: [], level: [] });
  const [filterLoading, setFilterLoading] = useState(true);
  const [sortConfig, setSortConfig] = useState({
    key: "overall_solving_percentage",
    direction: "desc",
  });
  const [totalScenarios, setTotalScenarios] = useState(0);
  const [showModal, setShowModal] = useState(false);
  const [modalData, setModalData] = useState([]);
  const [selectedModel, setSelectedModel] = useState("");
  const [modalLoading, setModalLoading] = useState(false);

  const handleRowClick = (row) => {
    setSelectedModel(row.model_name);
    setModalLoading(true);
    setShowModal(true);
    getModelDetails(row.model_name)
      .then((res) => { setModalData(res.data); setModalLoading(false); })
      .catch(() => setModalData([]));
  };

  useEffect(() => {
    Promise.all([getTaskOptions(), getLevelOptions()]).then(([tasksRes, levelsRes]) => {
      setTaskOptions(tasksRes.data.map((task) => ({ value: task, color: "purple" })));
      setLevelOptions(levelsRes.data.map((level) => ({ value: level, color: "purple" })));
    });
  }, []);

  useEffect(() => {
    setFilterLoading(true);
    getLeaderboard(filters.task, filters.level)
      .then((res) => {
        const withIndex = res.data.map((entry, idx) => ({ ...entry, index: idx }));
        setFilterData(withIndex);
        if (res.data.length > 0) setTotalScenarios(res.data[0].total_scenarios);
        setFilterLoading(false);
      })
      .catch(() => setFilterLoading(false));
  }, [filters]);

  useEffect(() => {
    setIsLoading(true);
    Promise.all([getDetailedResults(), getLegend()])
      .then(([detailedRes, legendRes]) => {
        setDetailed(detailedRes.data);
        const CATEGORY_CODES = Object.fromEntries(
          legendRes.data
            .filter((x) =>
              ["Code Generation", "Logical Reasoning", "Math Problems", "Language Understanding"].includes(x.meaning)
            )
            .map(({ meaning, code }) => [meaning, code])
        );
        const LEVEL_CODES = Object.fromEntries(
          legendRes.data
            .filter((x) => ["Easy", "Medium", "Hard"].includes(x.meaning))
            .map(({ meaning, code }) => [meaning, code])
        );
        const LEVELS = Object.values(LEVEL_CODES);
        const cols = [
          { header: "Model", accessor: "model_name", cell: (v) => v },
          ...Object.entries(CATEGORY_CODES).map(([catName, catCode]) => ({
            header: catName,
            columns: LEVELS.map((lvl) => ({
              header: lvl,
              accessor: `${catCode}-${lvl}`,
              cell: (_v, row) => {
                const info = row.breakdown?.[`${catCode}-${lvl}`];
                return info ? `${info.solved}/${info.total} (${info.percentage}%)` : "—";
              },
            })),
          })),
        ];
        setDetailedCols(cols);
      })
      .finally(() => setIsLoading(false));
  }, []);

  const leaderboardColumns = [
    {
      header: "Model",
      accessor: "model_name",
      sortable: true,
      cell: (value, row) => {
        const medals = ["🥇", "🥈", "🥉"];
        const medal = medals[row.index] || "";
        return (
          <span
            className="font-medium text-gray-900 cursor-pointer hover:text-purple-700"
            onClick={() => handleRowClick(row)}
            title="View question details"
          >
            {medal} {value}
          </span>
        );
      },
    },
    {
      header: "Overall Fully Solved Scenarios (FS)",
      accessor: "overall_fully_solved",
      sortable: true,
      cell: (value) => <span className="font-mono">{value}/{totalScenarios}</span>,
    },
    {
      header: "Overall Partial Solving Percentage (PS)",
      accessor: "overall_solving_percentage",
      sortable: true,
      cell: (value) => (
        <div className="flex items-center">
          <div className="w-full bg-gray-200 rounded-full h-2.5 mr-2">
            <div
              className="bg-gradient-to-r from-purple-500 to-violet-600 h-2.5 rounded-full"
              style={{ width: `${value}%` }}
            />
          </div>
          <span className="font-medium">{value}%</span>
        </div>
      ),
    },
    ...(filters.task.length > 0 || filters.level.length > 0
      ? [
          {
            header: "Filtered Fully Solved Scenarios",
            accessor: "filtered_fully_solved",
            sortable: true,
            cell: (value, row) => (
              <span className="font-mono">{value}/{row.total_filtered_scenarios ?? "—"}</span>
            ),
          },
          {
            header: "Filtered Partial Solving %",
            accessor: "filtered_solving_percentage",
            sortable: true,
            cell: (value) => (
              <div className="flex items-center">
                <div className="w-full bg-gray-200 rounded-full h-2.5 mr-2">
                  <div
                    className="bg-gradient-to-r from-purple-500 to-violet-600 h-2.5 rounded-full"
                    style={{ width: `${value}%` }}
                  />
                </div>
                <span className="font-medium">{value}%</span>
              </div>
            ),
          },
        ]
      : []),
  ];

  const handleSort = (key) => {
    setSortConfig((prev) => ({
      key,
      direction: prev.key === key && prev.direction === "asc" ? "desc" : "asc",
    }));
  };

  const toggleFilter = (type, value) => {
    setFilters((prev) => ({
      ...prev,
      [type]: prev[type].includes(value)
        ? prev[type].filter((v) => v !== value)
        : [...prev[type], value],
    }));
  };

  const clearFilters = () => setFilters({ task: [], level: [] });

  return (
    <motion.section
      id="leaderboard"
      className="relative min-h-screen flex items-center justify-center text-gray-800 py-24 overflow-hidden bg-transparent"
      style={{ background: "none" }}
    >
      <div className="relative max-w-5xl mx-auto px-8 z-10 w-full">
        <div className="text-center mb-8">
          <div className="inline-block mb-2 py-1 px-3 border-l-4 border-purple-500 bg-purple-50 rounded-r-md">
            <span className="text-sm font-medium tracking-wider uppercase text-purple-700">
              OmarBench Rankings
            </span>
          </div>
          <h2 className="text-3xl font-extrabold text-gray-900 mb-1">
            Core Task Leaderboard
          </h2>
          <p className="text-md text-gray-600 max-w-3xl mx-auto">
            LLM performance across Code Generation, Logical Reasoning, Math Problems & Language Understanding
          </p>
        </div>

        {/* Filters */}
        <div className="mb-6 bg-white rounded-xl shadow-sm border border-gray-100 p-4">
          <div className="flex justify-between items-center">
            <div className="flex gap-2 flex-wrap">
              {filters.task.map((t) => (
                <span key={t} className="inline-flex items-center gap-1 bg-purple-100 text-purple-700 text-xs px-2 py-1 rounded-full">
                  {t}
                  <button onClick={() => toggleFilter("task", t)} className="hover:text-purple-900">×</button>
                </span>
              ))}
              {filters.level.map((l) => (
                <span key={l} className="inline-flex items-center gap-1 bg-violet-100 text-violet-700 text-xs px-2 py-1 rounded-full">
                  {l}
                  <button onClick={() => toggleFilter("level", l)} className="hover:text-violet-900">×</button>
                </span>
              ))}
              {(filters.task.length > 0 || filters.level.length > 0) && (
                <button onClick={clearFilters} className="text-xs text-gray-400 hover:text-gray-600 underline">
                  Clear all
                </button>
              )}
            </div>
            <button
              onClick={() => setShowFilters((p) => !p)}
              className="flex items-center gap-1.5 text-sm text-gray-600 hover:text-purple-700 border border-gray-200 rounded-md px-3 py-1.5"
            >
              <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 4a1 1 0 011-1h16a1 1 0 011 1v2a1 1 0 01-.293.707L13 13.414V19a1 1 0 01-.553.894l-4 2A1 1 0 017 21v-7.586L3.293 6.707A1 1 0 013 6V4z" />
              </svg>
              Filters
            </button>
          </div>

          <AnimatePresence>
            {showFilters && (
              <motion.div
                initial={{ height: 0, opacity: 0 }}
                animate={{ height: "auto", opacity: 1 }}
                exit={{ height: 0, opacity: 0 }}
                className="overflow-hidden"
              >
                <div className="pt-4 grid grid-cols-2 gap-4 border-t border-gray-100 mt-3">
                  <div>
                    <p className="text-xs font-semibold text-gray-500 uppercase mb-2">Task Category</p>
                    <div className="flex flex-wrap gap-2">
                      {taskOptions.map(({ value }) => (
                        <button
                          key={value}
                          onClick={() => toggleFilter("task", value)}
                          className={`text-xs px-2 py-1 rounded-full border transition-colors ${
                            filters.task.includes(value)
                              ? "bg-purple-500 text-white border-purple-500"
                              : "bg-white text-gray-600 border-gray-200 hover:border-purple-300"
                          }`}
                        >
                          {value}
                        </button>
                      ))}
                    </div>
                  </div>
                  <div>
                    <p className="text-xs font-semibold text-gray-500 uppercase mb-2">Difficulty</p>
                    <div className="flex flex-wrap gap-2">
                      {levelOptions.map(({ value }) => (
                        <button
                          key={value}
                          onClick={() => toggleFilter("level", value)}
                          className={`text-xs px-2 py-1 rounded-full border transition-colors ${
                            filters.level.includes(value)
                              ? "bg-violet-500 text-white border-violet-500"
                              : "bg-white text-gray-600 border-gray-200 hover:border-violet-300"
                          }`}
                        >
                          {value}
                        </button>
                      ))}
                    </div>
                  </div>
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>

        {/* Main leaderboard table */}
        <div className="bg-white rounded-xl shadow-md overflow-hidden mb-6">
          <Table
            columns={leaderboardColumns}
            data={filterData}
            isLoading={filterLoading}
            sortConfig={sortConfig}
            onSort={handleSort}
          />
        </div>

        {/* Detailed breakdown toggle */}
        <div className="text-center">
          <button
            onClick={() => setShowFull((p) => !p)}
            className="text-sm text-purple-600 hover:text-purple-800 underline"
          >
            {showFull ? "Hide" : "Show"} detailed category breakdown
          </button>
        </div>

        <AnimatePresence>
          {showFull && (
            <motion.div
              initial={{ height: 0, opacity: 0 }}
              animate={{ height: "auto", opacity: 1 }}
              exit={{ height: 0, opacity: 0 }}
              className="overflow-hidden mt-4"
            >
              <div className="bg-white rounded-xl shadow-md overflow-hidden">
                <Table
                  columns={detailedCols}
                  data={detailed}
                  isLoading={isLoading}
                  sortConfig={null}
                  onSort={null}
                />
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        {/* Model detail modal */}
        <AnimatePresence>
          {showModal && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="fixed inset-0 flex items-center justify-center z-50 bg-black/40"
              onClick={() => setShowModal(false)}
            >
              <motion.div
                initial={{ scale: 0.85, opacity: 0 }}
                animate={{ scale: 1, opacity: 1 }}
                exit={{ scale: 0.85, opacity: 0 }}
                onClick={(e) => e.stopPropagation()}
                className="bg-white rounded-xl shadow-xl p-6 w-full max-w-3xl max-h-[80vh] overflow-y-auto relative"
              >
                <button
                  className="absolute top-3 right-4 text-gray-400 hover:text-gray-700 text-2xl"
                  onClick={() => setShowModal(false)}
                >
                  ×
                </button>
                <h3 className="text-lg font-bold mb-4 text-gray-800">
                  Question Details — {selectedModel}
                </h3>
                {modalLoading ? (
                  <div className="flex justify-center py-8">
                    <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-purple-500" />
                  </div>
                ) : modalData.length === 0 ? (
                  <p className="text-gray-500 text-center py-8">No details available.</p>
                ) : (
                  <div className="space-y-3">
                    {modalData.map((item, i) => (
                      <div key={i} className={`p-3 rounded-lg border-l-4 ${item.response === "pass" ? "border-green-400 bg-green-50" : "border-red-400 bg-red-50"}`}>
                        <div className="flex justify-between items-start mb-1">
                          <span className="text-xs font-semibold text-gray-500">{item.scenario_name} · {item.task_type}</span>
                          <span className={`text-xs font-bold px-2 py-0.5 rounded-full ${item.response === "pass" ? "bg-green-200 text-green-700" : "bg-red-200 text-red-700"}`}>
                            {item.response}
                          </span>
                        </div>
                        <p className="text-sm text-gray-800 font-medium mb-1">{item.question_text}</p>
                        <p className="text-xs text-gray-500">Expected: <span className="text-gray-700">{item.correct_answer}</span></p>
                        <p className="text-xs text-gray-500">Model: <span className="text-gray-700">{item.model_answer}</span></p>
                      </div>
                    ))}
                  </div>
                )}
              </motion.div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </motion.section>
  );
}
