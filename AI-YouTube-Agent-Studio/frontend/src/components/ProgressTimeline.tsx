import React from 'react';
import { Circle } from 'lucide-react';

interface ProgressTimelineProps {
  steps: { label: string; status: 'pending' | 'active' | 'complete' }[];
}

export const ProgressTimeline: React.FC<ProgressTimelineProps> = ({ steps }) => {
  return (
    <div className="flex items-center justify-between w-full px-4 py-8">
      {steps.map((step, i) => (
        <React.Fragment key={i}>
          <div className="flex flex-col items-center gap-2 relative z-10">
            <div className={`
              p-1 rounded-full transition-all duration-500
              ${step.status === 'complete' ? 'bg-neonGreen shadow-neon-green' : ''}
              ${step.status === 'active' ? 'bg-neonBlue shadow-neon-blue animate-pulse' : ''}
              ${step.status === 'pending' ? 'bg-slate-700' : ''}
            `}>
              <Circle size={12} className={step.status === 'complete' ? 'text-slate-900' : 'text-white'} />
            </div>
            <span className={`text-[10px] font-bold uppercase tracking-tighter ${step.status === 'pending' ? 'text-slate-600' : 'text-slate-300'}`}>
              {step.label}
            </span>
          </div>
          {i < steps.length - 1 && (
            <div className="flex-1 h-px mx-2 bg-slate-800 relative overflow-hidden">
              <div
                className="absolute top-0 left-0 h-full bg-neonBlue transition-all duration-1000"
                style={{ width: steps[i].status === 'complete' ? '100%' : '0%' }}
              />
            </div>
          )}
        </React.Fragment>
      ))}
    </div>
  );
};
