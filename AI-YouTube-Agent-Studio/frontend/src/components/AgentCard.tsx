import React from 'react';
import { User, Activity, CheckCircle2, AlertCircle, Loader2 } from 'lucide-react';

interface AgentCardProps {
  name: string;
  role: string;
  status: 'waiting' | 'working' | 'complete' | 'error';
}

const statusConfig = {
  waiting: { color: 'text-slate-500', bg: 'bg-slate-500/10', border: 'border-slate-500/30', icon: <User size={16} />, label: 'IDLE' },
  working: { color: 'text-neonBlue', bg: 'bg-neonBlue/10', border: 'border-neonBlue/50', icon: <Loader2 size={16} className="animate-spin" />, label: 'ACTIVE' },
  complete: { color: 'text-neonGreen', bg: 'bg-neonGreen/10', border: 'border-neonGreen/50', icon: <CheckCircle2 size={16} />, label: 'DONE' },
  error: { color: 'text-red-500', bg: 'bg-red-500/10', border: 'border-red-500/50', icon: <AlertCircle size={16} />, label: 'FAILED' },
};

export const AgentCard: React.FC<AgentCardProps> = ({ name, role, status }) => {
  const config = statusConfig[status];

  return (
    <div className={`glass-panel p-4 rounded-lg border-l-4 ${config.border} transition-all duration-500 hover:bg-slate-800/50`}>
      <div className="flex justify-between items-start mb-2">
        <div>
          <h3 className="font-bold text-slate-200">{name}</h3>
          <p className="text-xs text-slate-500 uppercase tracking-wider">{role}</p>
        </div>
        <div className={`flex items-center gap-1.5 px-2 py-0.5 rounded text-[10px] font-bold ${config.bg} ${config.color} border ${config.border}`}>
          {config.icon}
          {config.label}
        </div>
      </div>
      <div className="w-full bg-slate-700 h-1 rounded-full overflow-hidden">
        <div
          className={`h-full transition-all duration-1000 ${status === 'complete' ? 'w-full bg-neonGreen' : status === 'working' ? 'w-1/3 animate-pulse bg-neonBlue' : 'w-0 bg-slate-500'}`}
        />
      </div>
    </div>
  );
};
