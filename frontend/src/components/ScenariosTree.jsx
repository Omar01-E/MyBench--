// OmarBench — by Omar
import React, { useEffect, useState } from "react";
import { getScenarios, getScenarioQuestions } from "../services/api";
import { motion, AnimatePresence } from "framer-motion";

export default function ScenariosTree() {
  const [scenarios, setScenarios] = useState([]);
  const [expanded, setExpanded] = useState({});
  const [questions, setQuestions] = useState({});
  const [loading, setLoading] = useState(true);
  const [filters, setFilters] = useState({ category: [], level: [] });
  const [showFilters, setShowFilters] = useState(false);

  useEffect(() => {
    setLoading(true);
    getScenarios()
      .then((res) => setScenarios(Array.isArray(res.data) ? res.data : res.data ?? []))
      .catch((error) => console.error("Failed to load scenarios:", error))
      .finally(() => setLoading(false));
  }, []);

  const toggleScenario = async (name) => {
    setExpanded((p) => ({ ...p, [name]: !p[name] }));
    if (!questions[name]) {
      try {
        const res = await getScenarioQuestions(name);
        setQuestions((p) => ({ ...p, [name]: Array.isArray(res.data) ? res.data : [] }));
      } catch (e) {
        console.error(e);
        setQuestions((p) => ({ ...p, [name]: [] }));
      }
    }
  };

  const toggleFilter = (type, value) => {
    setFilters((prev) => ({
      ...prev,
      [type]: prev[type].includes(value)
        ? prev[type].filter((v) => v !== value)
        : [...prev[type], value],
    }));
  };

  const clearFilters = () => setFilters({ category: [], level: [] });

  const allCategories = [...new Set(scenarios.flatMap((s) => s.categories || []))];
  const allLevels = [...new Set(scenarios.flatMap((s) => s.levels || []))];

  const filteredScenarios = scenarios.filter((s) => {
    const catMatch = filters.category.length === 0 || (s.categories || []).some((c) => filters.category.includes(c));
    const lvlMatch = filters.level.length === 0 || (s.levels || []).some((l) => filters.level.includes(l));
    return catMatch && lvlMatch;
  });

  const levelColor = { Easy: "green", Medium: "yellow", Hard: "red" };

  return (
    <motion.section
      id="scenarios"
      className="relative min-h-screen flex items-center justify-center text-gray-800 py-24 overflow-hidden bg-transparent"
      style={{ background: "none" }}
    >
      <div className="relative max-w-5xl mx-auto px-8 z-10 w-full">
        <div className="text-center mb-8">
          <div className="inline-block mb-2 py-1 px-3 border-l-4 border-violet-500 bg-violet-50 rounded-r-md">
            <span className="text-sm font-medium tracking-wider uppercase text-violet-700">
              Dataset Explorer
            </span>
          </div>
          <h2 className="text-3xl font-extrabold text-gray-900 mb-1">Challenge Scenarios</h2>
          <p className="text-md text-gray-600 max-w-3xl mx-auto">
            Browse the {scenarios.length} benchmark scenarios — expand to see individual questions
          </p>
        </div>

        {/* Filter bar */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-4 mb-6">
          <div className="flex justify-between items-center">
            <div className="flex gap-2 flex-wrap">
              {filters.category.map((c) => (
                <span key={c} className="inline-flex items-center gap-1 bg-purple-100 text-purple-700 text-xs px-2 py-1 rounded-full">
                  {c}
                  <button onClick={() => toggleFilter("category", c)}>×</button>
                </span>
              ))}
              {filters.level.map((l) => (
                <span key={l} className="inline-flex items-center gap-1 bg-violet-100 text-violet-700 text-xs px-2 py-1 rounded-full">
                  {l}
                  <button onClick={() => toggleFilter("level", l)}>×</button>
                </span>
              ))}
              {(filters.category.length > 0 || filters.level.length > 0) && (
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
              Filter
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
                    <p className="text-xs font-semibold text-gray-500 uppercase mb-2">Category</p>
                    <div className="flex flex-wrap gap-2">
                      {allCategories.map((c) => (
                        <button
                          key={c}
                          onClick={() => toggleFilter("category", c)}
                          className={`text-xs px-2 py-1 rounded-full border transition-colors ${
                            filters.category.includes(c)
                              ? "bg-purple-500 text-white border-purple-500"
                              : "bg-white text-gray-600 border-gray-200 hover:border-purple-300"
                          }`}
                        >
                          {c}
                        </button>
                      ))}
                    </div>
                  </div>
                  <div>
                    <p className="text-xs font-semibold text-gray-500 uppercase mb-2">Difficulty</p>
                    <div className="flex flex-wrap gap-2">
                      {allLevels.map((l) => (
                        <button
                          key={l}
                          onClick={() => toggleFilter("level", l)}
                          className={`text-xs px-2 py-1 rounded-full border transition-colors ${
                            filters.level.includes(l)
                              ? "bg-violet-500 text-white border-violet-500"
                              : "bg-white text-gray-600 border-gray-200 hover:border-violet-300"
                          }`}
                        >
                          {l}
                        </button>
                      ))}
                    </div>
                  </div>
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>

        {/* Scenarios list */}
        {loading ? (
          <div className="flex justify-center py-16">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-500" />
          </div>
        ) : (
          <div className="space-y-3">
            {filteredScenarios.map((s) => (
              <div key={s.scenario_name} className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
                <button
                  onClick={() => toggleScenario(s.scenario_name)}
                  className="w-full flex items-center justify-between px-6 py-4 hover:bg-purple-50/50 transition-colors text-left"
                >
                  <div className="flex items-center gap-3">
                    <motion.svg
                      xmlns="http://www.w3.org/2000/svg"
                      className="h-4 w-4 text-purple-500 flex-shrink-0"
                      fill="none"
                      viewBox="0 0 24 24"
                      stroke="currentColor"
                      animate={{ rotate: expanded[s.scenario_name] ? 90 : 0 }}
                      transition={{ duration: 0.2 }}
                    >
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </motion.svg>
                    <span className="font-medium text-gray-800">{s.scenario_name}</span>
                  </div>
                  <div className="flex items-center gap-2">
                    {(s.categories || []).map((cat) => (
                      <span key={cat} className="text-xs bg-purple-100 text-purple-700 px-2 py-0.5 rounded-full">{cat}</span>
                    ))}
                    {(s.levels || []).map((lvl) => (
                      <span
                        key={lvl}
                        className={`text-xs px-2 py-0.5 rounded-full font-medium
                          ${lvl === "Easy" ? "bg-green-100 text-green-700" : ""}
                          ${lvl === "Medium" ? "bg-yellow-100 text-yellow-700" : ""}
                          ${lvl === "Hard" ? "bg-red-100 text-red-700" : ""}
                        `}
                      >
                        {lvl}
                      </span>
                    ))}
                    <span className="text-xs text-gray-400">{s.question_count} Q</span>
                  </div>
                </button>

                <AnimatePresence>
                  {expanded[s.scenario_name] && (
                    <motion.div
                      initial={{ height: 0, opacity: 0 }}
                      animate={{ height: "auto", opacity: 1 }}
                      exit={{ height: 0, opacity: 0 }}
                      className="overflow-hidden border-t border-gray-100"
                    >
                      {!questions[s.scenario_name] ? (
                        <div className="flex justify-center py-4">
                          <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-purple-400" />
                        </div>
                      ) : questions[s.scenario_name].length === 0 ? (
                        <p className="text-gray-400 text-sm px-6 py-4">No questions found.</p>
                      ) : (
                        <ul className="divide-y divide-gray-50">
                          {questions[s.scenario_name].map((q, i) => (
                            <li key={i} className="px-8 py-3 flex items-start gap-3">
                              <span className="text-xs font-mono text-purple-400 mt-0.5 w-5 shrink-0">{i + 1}.</span>
                              <span className="text-sm text-gray-700">{q.question}</span>
                              <div className="flex gap-1.5 ml-auto shrink-0">
                                <span className="text-xs bg-purple-50 text-purple-600 px-1.5 py-0.5 rounded">{q.task_category}</span>
                                <span className={`text-xs px-1.5 py-0.5 rounded
                                  ${q.question_level === "Easy" ? "bg-green-50 text-green-600" : ""}
                                  ${q.question_level === "Medium" ? "bg-yellow-50 text-yellow-600" : ""}
                                  ${q.question_level === "Hard" ? "bg-red-50 text-red-600" : ""}
                                `}>{q.question_level}</span>
                              </div>
                            </li>
                          ))}
                        </ul>
                      )}
                    </motion.div>
                  )}
                </AnimatePresence>
              </div>
            ))}
          </div>
        )}
      </div>
    </motion.section>
  );
}
