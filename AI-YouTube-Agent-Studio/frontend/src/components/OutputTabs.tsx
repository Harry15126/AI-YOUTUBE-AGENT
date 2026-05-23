import React, { useState } from 'react';

interface OutputTabsProps {
  content: { [key: string]: string };
}

export const OutputTabs: React.FC<OutputTabsProps> = ({ content }) => {
  const tabs = ['Ideas', 'Script', 'Scenes', 'Assets', 'SEO'];
  const [activeTab, setActiveTab] = useState(tabs[0]);

  return (
    <div className="glass-panel rounded-lg h-full flex flex-col overflow-hidden">
      <div className="flex border-b border-neonBlue/20 bg-slate-900/50">
        {tabs.map(tab => (
          <button
            key={tab}
            onClick={() => setActiveTab(tab)}
            className={`px-6 py-3 text-xs font-bold uppercase tracking-widest transition-all duration-300 ${
              activeTab === tab
                ? 'text-neonBlue border-b-2 border-neonBlue bg-neonBlue/5'
                : 'text-slate-500 hover:text-slate-300'
            }`}
          >
            {tab}
          </button>
        ))}
      </div>
      <div className="p-6 overflow-y-auto h-full custom-scrollbar">
        <div className="prose prose-invert max-w-none">
          {content[activeTab] ? (
            <div className="text-slate-300 leading-relaxed whitespace-pre-wrap">
              {content[activeTab]}
            </div>
          ) : (
            <div className="text-slate-600 italic flex items-center justify-center h-full gap-2">
              <span className="opacity-50">Waiting for mission data...</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
