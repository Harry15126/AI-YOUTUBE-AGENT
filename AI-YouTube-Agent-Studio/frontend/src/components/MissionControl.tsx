import React, { useState, useEffect, useRef } from 'react';
import { Rocket, Search, AlertCircle } from 'lucide-react';
import { AgentCard } from './AgentCard';
import { ActivityLog } from './ActivityLog';
import { ProgressTimeline } from './ProgressTimeline';
import { OutputTabs } from './OutputTabs';

interface AgentState {
  [key: string]: 'waiting' | 'working' | 'complete' | 'error';
}

interface LogEntry {
  timestamp: string;
  message: string;
  type: 'info' | 'success' | 'error' | 'thought';
}

interface MissionState {
  status: string;
  progress: number;
  agents: AgentState;
  logs: LogEntry[];
  output: { [key: string]: string };
}

export const MissionControl: React.FC = () => {
  const [topic, setTopic] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Real Mission State
  const [missionData, setMissionData] = useState<MissionState | null>(null);
  const eventSourceRef = useRef<EventSource | null>(null);

  const cleanupSSE = () => {
    if (eventSourceRef.current) {
      eventSourceRef.current.close();
      eventSourceRef.current = null;
    }
  };

  useEffect(() => {
    return () => cleanupSSE();
  }, []);

  const handleGenerate = async () => {
    setError(null);
    setIsGenerating(true);
    cleanupSSE();

    try {
      const response = await fetch('http://localhost:8000/api/start-mission', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic }),
      });

      if (!response.ok) throw new Error(`Backend error: ${response.statusText}`);

      const { mission_id } = await response.json();

      // Start SSE Stream
      const es = new EventSource(`http://localhost:8000/api/mission-stream/${mission_id}`);
      eventSourceRef.current = es;

      es.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data);
          setMissionData(data);
          if (data.status === 'complete' || data.status === 'error') {
            setIsGenerating(false);
            if (data.status === 'error') setError("Mission encountered a critical failure.");
            // We don't close SSE immediately to ensure final state is captured,
            // but the simulator closes it anyway.
          }
        } catch (e) {
          console.error("SSE Parse Error:", e);
        }
      };

      es.onerror = (err) => {
        console.error("SSE Connection Error:", err);
        // EventSource automatically tries to reconnect.
        // We only set an error if the backend is completely unreachable.
      };

    } catch (err: any) {
      setError(err.message || "Failed to start mission. Is the backend running?");
      setIsGenerating(false);
    }
  };

  // Map backend agent states to the card components
  const activeAgents = missionData ? Object.entries(missionData.agents).map(([name, status]) => ({
    name,
    role: name === 'Nova' ? 'Researcher' : name === 'Scribe' ? 'Scriptwriter' : name === 'Vision' ? 'Director' : 'Optimizer',
    status: status as any
  })) : [];

  const timelineSteps = [
    { label: 'Research', status: (missionData?.agents['Nova'] === 'complete' ? 'complete' : (missionData?.agents['Nova'] === 'working' ? 'active' : 'pending')) as any },
    { label: 'Scripting', status: (missionData?.agents['Scribe'] === 'complete' ? 'complete' : (missionData?.agents['Scribe'] === 'working' ? 'active' : 'pending')) as any },
    { label: 'Planning', status: (missionData?.agents['Vision'] === 'complete' ? 'complete' : (missionData?.agents['Vision'] === 'working' ? 'active' : 'pending')) as any },
    { label: 'SEO', status: (missionData?.agents['Optimizer'] === 'complete' ? 'complete' : (missionData?.agents['Optimizer'] === 'working' ? 'active' : 'pending')) as any },
  ];

  return (
    <div className="min-h-screen futuristic-grid p-6 flex flex-col gap-6">
      {/* Header / Control Bar */}
      <header className="glass-panel p-6 rounded-2xl flex flex-col md:flex-row items-center justify-between gap-6 border-b-4 border-b-neonBlue">
        <div className="flex items-center gap-4">
          <div className="p-3 bg-neonBlue/20 rounded-xl border border-neonBlue/50 shadow-neon-blue">
            <Rocket className="text-neonBlue" size={32} />
          </div>
          <div className="text-left">
            <h1 className="text-2xl font-black tracking-tighter neon-text-blue uppercase italic">
              AI-YouTube Studio <span className="text-slate-500 font-normal not-italic">v1.0.0</span>
            </h1>
            <p className="text-xs text-slate-500 uppercase tracking-widest">Mission Control Interface // Local Node</p>
          </div>
        </div>

        <div className="flex w-full md:w-auto items-center gap-3 glass-panel p-2 rounded-xl border-neonBlue/30">
          <div className="flex items-center gap-2 px-4 text-slate-400">
            <Search size={18} />
            <input
              type="text"
              placeholder="Enter mission topic..."
              className="bg-transparent border-none outline-none text-slate-200 placeholder:text-slate-600 w-full md:w-80 font-mono text-sm"
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleGenerate()}
            />
          </div>
          <button
            onClick={handleGenerate}
            disabled={!topic || isGenerating}
            className={`
              px-6 py-2 rounded-lg font-bold uppercase text-xs tracking-widest transition-all
              ${isGenerating
                ? 'bg-slate-700 text-slate-500 cursor-not-allowed'
                : 'bg-neonBlue text-slate-900 hover:bg-white hover:shadow-neon-blue active:scale-95'}
            `}
          >
            {isGenerating ? 'Executing...' : 'Generate Mission'}
          </button>
        </div>
      </header>

      {error && (
        <div className="glass-panel p-4 rounded-lg border-red-500/50 bg-red-500/10 text-red-400 flex items-center gap-3 animate-in fade-in slide-in-from-top-2">
          <AlertCircle size={20} />
          <span className="text-sm font-mono">{error}</span>
        </div>
      )}

      <div className="grid grid-cols-12 gap-6 h-[calc(100vh-200px)]">
        {/* Left Column: Agents & Timeline */}
        <div className="col-span-12 lg:col-span-3 flex flex-col gap-6">
          <section className="flex flex-col gap-3">
            <h2 className="text-[10px] font-bold text-slate-500 uppercase tracking-widest px-2">Active Operatives</h2>
            {activeAgents.length > 0 ? (
              activeAgents.map(agent => (
                <AgentCard key={agent.name} {...agent} />
              ))
            ) : (
              <div className="text-center p-4 text-slate-600 italic text-xs">No active operatives</div>
            )}
          </section>

          <section className="glass-panel p-4 rounded-lg flex-1 flex flex-col gap-4">
            <h2 className="text-[10px] font-bold text-slate-500 uppercase tracking-widest px-2">Mission Sequence</h2>
            <div className="flex-1 flex flex-col justify-center">
              <ProgressTimeline steps={timelineSteps} />
            </div>
          </section>
        </div>

        {/* Middle Column: Logs */}
        <div className="col-span-12 md:col-span-5 lg:col-span-4 flex flex-col h-full">
          <ActivityLog logs={missionData?.logs || []} />
        </div>

        {/* Right Column: Output */}
        <div className="col-span-12 md:col-span-7 lg:col-span-5 flex flex-col h-full">
          <OutputTabs content={missionData?.output || {}} />
        </div>
      </div>
    </div>
  );
};
