import React from "react";
import { PIPELINE_STAGES } from "../services/mockApi.js";

const dotColor = {
  gemini: "bg-accent-gemini",
  chatgpt: "bg-accent-chatgpt",
  claude: "bg-accent-claude",
};

const ringColor = {
  gemini: "ring-accent-gemini/40",
  chatgpt: "ring-accent-chatgpt/40",
  claude: "ring-accent-claude/40",
};

function StageIcon({ stage, status }) {
  const base =
    "flex h-9 w-9 items-center justify-center rounded-full border text-sm font-semibold";
  if (status === "done") {
    return (
      <div
        className={`${base} border-white/10 bg-emerald-500/15 text-emerald-300`}
        aria-label="completed"
      >
        <svg
          xmlns="http://www.w3.org/2000/svg"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2.5"
          strokeLinecap="round"
          strokeLinejoin="round"
          className="h-4 w-4"
        >
          <polyline points="20 6 9 17 4 12" />
        </svg>
      </div>
    );
  }
  if (status === "running") {
    return (
      <div
        className={`${base} border-white/10 bg-white/5 text-slate-100 ring-4 ${ringColor[stage]}`}
      >
        <span
          className={`h-3 w-3 animate-pulse rounded-full ${dotColor[stage]}`}
        />
      </div>
    );
  }
  return (
    <div className={`${base} border-white/5 bg-white/[0.02] text-slate-500`}>
      <span className={`h-2.5 w-2.5 rounded-full bg-white/10`} />
    </div>
  );
}

export default function Pipeline({ progress, isRunning }) {
  return (
    <div className="card p-5 sm:p-6">
      <div className="mb-4 flex items-center justify-between">
        <div>
          <h3 className="text-sm font-semibold tracking-wide text-slate-200">
            Refinement Pipeline
          </h3>
          <p className="mt-0.5 text-xs text-slate-500">
            Three-stage chain: Gemini → ChatGPT → Claude
          </p>
        </div>
        <span
          className={`chip ${
            isRunning ? "border-accent-gemini/40 text-accent-gemini" : ""
          }`}
        >
          <span
            className={`h-1.5 w-1.5 rounded-full ${
              isRunning ? "bg-accent-gemini animate-pulse" : "bg-slate-500"
            }`}
          />
          {isRunning ? "Running" : "Idle"}
        </span>
      </div>

      <ol className="grid gap-4 sm:grid-cols-3">
        {PIPELINE_STAGES.map((stage, idx) => {
          const state = progress[stage.id];
          const status = state?.status ?? "idle";
          const pct = Math.round((state?.progress ?? 0) * 100);
          return (
            <li
              key={stage.id}
              className="relative flex flex-col gap-3 rounded-xl border border-white/5 bg-white/[0.02] p-4"
            >
              <div className="flex items-center gap-3">
                <StageIcon stage={stage.id} status={status} />
                <div className="min-w-0">
                  <div className="flex items-center gap-2">
                    <span className="text-sm font-semibold text-slate-100">
                      {stage.label}
                    </span>
                    <span className="text-[10px] uppercase tracking-wider text-slate-500">
                      Step {idx + 1}
                    </span>
                  </div>
                  <p className="text-xs text-slate-400">{stage.role}</p>
                </div>
              </div>

              <p className="text-xs leading-relaxed text-slate-500">
                {stage.description}
              </p>

              <div className="h-1 w-full overflow-hidden rounded-full bg-white/5">
                <div
                  className={`h-full rounded-full transition-all duration-500 ${dotColor[stage.id]}`}
                  style={{ width: `${pct}%` }}
                />
              </div>
            </li>
          );
        })}
      </ol>
    </div>
  );
}
