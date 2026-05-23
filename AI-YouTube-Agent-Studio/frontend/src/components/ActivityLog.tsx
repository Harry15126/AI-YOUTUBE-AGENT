import React from 'react';
import { Terminal } from 'lucide-react';

interface ActivityLogProps {
  logs: { timestamp: string; message: string; type: 'info' | 'success' | 'error' | 'thought' }[];
}

export const ActivityLog: React.FC<ActivityLogProps> = ({ logs }) => {
  return (
    <div className="glass-panel rounded-lg flex flex-col h-full overflow-hidden">
      <div className="p-3 border-b border-neonBlue/20 flex items-center gap-2 bg-slate-900/50">
        <Terminal size={16} className="text-neonBlue" />
        <span className="text-xs font-bold uppercase tracking-widest neon-text-blue">Mission Activity Log</span>
      </div>
      <div className="p-4 font-mono text-sm custom-scrollbar overflow-y-auto h-full flex flex-col gap-2">
        {logs.length === 0 && <div className="text-slate-600 italic">Awaiting mission parameters...</div>}
        {logs.map((log, i) => (
          <div key={i} className="flex gap-3 animate-in fade-in slide-in-from-left-2 duration-300">
            <span className="text-slate-600 shrink-0">[{log.timestamp}]</span>
            <span className={`
              ${log.type === 'success' ? 'text-neonGreen' : ''}
              ${log.type === 'error' ? 'text-red-400' : ''}
              ${log.type === 'thought' ? 'text-neonPurple italic' : ''}
              ${log.type === 'info' ? 'text-slate-300' : ''}
            `}>
              {log.type === 'thought' ? `> ${log.message}` : log.message}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
};
