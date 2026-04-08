// OmarBench — by Omar
import React, { useEffect, useState } from "react";
import { getFooterInfo } from "../services/api";

export default function Footer() {
  const [footerData, setFooterData] = useState({
    contact: { title: "Contact", icon: "", content: "" },
    acknowledgments: [],
    ethics: "",
    links: [],
    copyright: "OmarBench Project — Developed by Omar. All rights reserved.",
  });
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    getFooterInfo()
      .then((res) => {
        setFooterData(res.data);
        setIsLoading(false);
      })
      .catch((error) => {
        console.error("Error fetching footer data:", error);
        setIsLoading(false);
      });
  }, []);

  return (
    <footer className="relative pt-16 pb-8 text-gray-800 overflow-hidden bg-transparent">
      <div className="absolute top-10 right-10 w-40 h-40 bg-purple-300/20 rounded-full blur-3xl" />
      <div className="absolute bottom-10 left-10 w-60 h-60 bg-violet-300/20 rounded-full blur-3xl" />

      <div className="relative max-w-5xl mx-auto z-10 px-6">
        {/* Omar watermark banner */}
        <div className="text-center mb-10">
          <span className="inline-flex items-center gap-2 text-xs tracking-widest uppercase font-semibold text-purple-400 border border-purple-200 rounded-full px-4 py-1.5">
            <svg className="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
            </svg>
            Developed &amp; maintained by Omar
          </span>
        </div>

        {!isLoading && (
          <div className="grid md:grid-cols-2 gap-10">
            {/* Acknowledgments */}
            <div className="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
              <div className="flex items-center mb-4">
                <div className="w-10 h-10 rounded-full bg-purple-100 flex items-center justify-center mr-3">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-purple-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z" />
                  </svg>
                </div>
                <h3 className="text-lg font-bold text-gray-800">Acknowledgments</h3>
              </div>
              <ul className="space-y-2 text-gray-600">
                {footerData.acknowledgments.map((item, index) => (
                  <li key={index} className="flex items-start">
                    <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-purple-500 mr-2 mt-0.5 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                    </svg>
                    <span>
                      {item.url ? (
                        <a href={item.url} className="text-purple-600 font-medium hover:text-purple-800 transition-colors" target="_blank" rel="noopener noreferrer">
                          {item.text}
                        </a>
                      ) : (
                        item.text
                      )}
                    </span>
                  </li>
                ))}
              </ul>
            </div>

            {/* Ethics */}
            <div className="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
              <div className="flex items-center mb-4">
                <div className="w-10 h-10 rounded-full bg-purple-100 flex items-center justify-center mr-3">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-purple-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
                  </svg>
                </div>
                <h3 className="text-lg font-bold text-gray-800">Ethics Statement</h3>
              </div>
              <p className="text-gray-600 text-sm mb-4">
                OmarBench is designed for transparent, reproducible research on LLM capabilities. All benchmark tasks are sourced responsibly and evaluated fairly.
              </p>
              <a
                href={footerData.ethics}
                target="_blank"
                rel="noopener noreferrer"
                className="text-purple-600 hover:underline text-sm"
              >
                View our Ethics policy →
              </a>
            </div>
          </div>
        )}

        <div className="mt-12 pt-6 border-t border-gray-200 text-center">
          <div className="text-gray-400 text-xs mt-2">
            &copy; {new Date().getFullYear()} {footerData.copyright}
          </div>
          <div className="text-purple-300 text-xs mt-1 font-medium tracking-widest uppercase">
            Omar
          </div>
        </div>
      </div>
    </footer>
  );
}
