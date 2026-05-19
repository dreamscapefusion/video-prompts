import React, { useMemo, useState } from "react";
import Pipeline from "./components/Pipeline.jsx";
import OutputCard from "./components/OutputCard.jsx";
import { refinePrompt } from "./services/mockApi.js";

const SAMPLES = [
  "A serene businesswoman meditating at sunrise on a rooftop",
  "Macro shot of a single coffee bean splashing into espresso",
  "Diverse team brainstorming around a glowing holographic display",
  "A child planting a tree in a sunlit meadow",
];

const INITIAL_PROGRESS = {
  gemini: { status: "idle", progress: 0 },
  chatgpt: { status: "idle", progress: 0 },
  claude: { status: "idle", progress: 0 },
};

export default function App() {
  const [idea, setIdea] = useState("");
  const [result, setResult] = useState(null);
  const [progress, setProgress] = useState(INITIAL_PROGRESS);
  const [isRunning, setIsRunning] = useState(false);
  const [error, setError] = useState("");

  const canSubmit = idea.trim().length > 0 && !isRunning;

  const handleRun = async () => {
    if (!canSubmit) return;
    setError("");
    setResult(null);
    setIsRunning(true);
    setProgress(INITIAL_PROGRESS);

    try {
      const data = await refinePrompt(idea, (event) => {
        setProgress((prev) => ({
          ...prev,
          [event.stage]: { status: event.status, progress: event.progress },
        }));
      });
      setResult(data);
    } catch (e) {
      setError(e.message || "Something went wrong.");
    } finally {
      setIsRunning(false);
    }
  };

  const handleClear = () => {
    setIdea("");
    setResult(null);
    setError("");
    setProgress(INITIAL_PROGRESS);
  };

  const keywordsCsv = useMemo(
    () => (result ? result.seo.keywords.join(", ") : ""),
    [result],
  );

  return (
    <div className="mx-auto flex min-h-full max-w-6xl flex-col gap-8 px-4 py-10 sm:px-6 lg:px-8">
      {/* Header */}
      <header className="flex flex-col items-start justify-between gap-4 sm:flex-row sm:items-center">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-gradient-to-br from-accent-gemini via-indigo-500 to-accent-claude shadow-glow">
            <svg
              xmlns="http://www.w3.org/2000/svg"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
              className="h-5 w-5 text-white"
            >
              <path d="M12 2 14.09 8.26 20.7 9l-5 4.87 1.18 6.88L12 17.27 6.12 20.75l1.18-6.88-5-4.87 6.61-.74L12 2z" />
            </svg>
          </div>
          <div>
            <h1 className="text-xl font-semibold tracking-tight text-white sm:text-2xl">
              Microstock Prompt Refinement
            </h1>
            <p className="text-xs text-slate-400 sm:text-sm">
              Transform a rough idea into a microstock-ready creative package.
            </p>
          </div>
        </div>
        <div className="flex items-center gap-2">
          <span className="chip">
            <span className="h-1.5 w-1.5 rounded-full bg-accent-gemini" />
            Gemini
          </span>
          <span className="chip">
            <span className="h-1.5 w-1.5 rounded-full bg-accent-chatgpt" />
            ChatGPT
          </span>
          <span className="chip">
            <span className="h-1.5 w-1.5 rounded-full bg-accent-claude" />
            Claude
          </span>
        </div>
      </header>

      {/* Input */}
      <section className="card p-5 sm:p-6">
        <label
          htmlFor="idea"
          className="mb-2 block text-sm font-medium text-slate-200"
        >
          Your idea
        </label>
        <p className="mb-3 text-xs text-slate-500">
          Describe the concept in plain English. Any length, any detail.
        </p>

        <textarea
          id="idea"
          value={idea}
          onChange={(e) => setIdea(e.target.value)}
          rows={3}
          placeholder="e.g. A confident young entrepreneur reviewing analytics on a laptop in a sunlit cafe"
          disabled={isRunning}
          className="w-full resize-none rounded-xl border border-white/10 bg-ink-800/80 px-4 py-3 text-sm text-slate-100 placeholder:text-slate-500 focus:border-accent-gemini/60 focus:outline-none focus:ring-2 focus:ring-accent-gemini/30 disabled:opacity-60"
        />

        <div className="mt-4 flex flex-col-reverse items-stretch justify-between gap-3 sm:flex-row sm:items-center">
          <div className="flex flex-wrap gap-2">
            {SAMPLES.map((s) => (
              <button
                key={s}
                type="button"
                disabled={isRunning}
                onClick={() => setIdea(s)}
                className="rounded-full border border-white/10 bg-white/[0.02] px-3 py-1 text-xs text-slate-400 transition hover:border-white/20 hover:text-slate-100 disabled:opacity-50"
              >
                {s}
              </button>
            ))}
          </div>

          <div className="flex items-center gap-2 sm:justify-end">
            <button
              type="button"
              onClick={handleClear}
              disabled={isRunning || (!idea && !result)}
              className="btn-ghost px-4 py-2.5 text-sm disabled:opacity-40"
            >
              Clear
            </button>
            <button
              type="button"
              onClick={handleRun}
              disabled={!canSubmit}
              className="btn-primary"
            >
              {isRunning ? (
                <>
                  <svg
                    className="h-4 w-4 animate-spin"
                    xmlns="http://www.w3.org/2000/svg"
                    fill="none"
                    viewBox="0 0 24 24"
                  >
                    <circle
                      className="opacity-25"
                      cx="12"
                      cy="12"
                      r="10"
                      stroke="currentColor"
                      strokeWidth="4"
                    />
                    <path
                      className="opacity-75"
                      fill="currentColor"
                      d="M4 12a8 8 0 018-8v4a4 4 0 00-4 4H4z"
                    />
                  </svg>
                  Refining…
                </>
              ) : (
                <>
                  Refine prompt
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    className="h-4 w-4"
                  >
                    <line x1="5" y1="12" x2="19" y2="12" />
                    <polyline points="12 5 19 12 12 19" />
                  </svg>
                </>
              )}
            </button>
          </div>
        </div>

        {error && (
          <div className="mt-4 rounded-lg border border-red-500/30 bg-red-500/10 px-4 py-3 text-sm text-red-200">
            {error}
          </div>
        )}
      </section>

      {/* Pipeline */}
      <Pipeline progress={progress} isRunning={isRunning} />

      {/* Output cards */}
      <section className="grid gap-5 lg:grid-cols-3">
        <OutputCard
          title="Optimized Master Prompt"
          subtitle="Production-ready, model-agnostic"
          accentClass="from-accent-gemini/20 to-transparent"
          iconClass="text-accent-gemini"
          badge="ChatGPT"
          loading={isRunning && !result}
          empty={!result}
          copyText={result?.masterPrompt ?? ""}
        >
          {result && (
            <p className="whitespace-pre-wrap font-mono text-[13px] leading-relaxed text-slate-200">
              {result.masterPrompt}
            </p>
          )}
        </OutputCard>

        <OutputCard
          title="Anti-Artifact Negative Prompt"
          subtitle="Common defects to suppress"
          accentClass="from-accent-claude/20 to-transparent"
          iconClass="text-accent-claude"
          badge="ChatGPT"
          loading={isRunning && !result}
          empty={!result}
          copyText={result?.negativePrompt ?? ""}
        >
          {result && (
            <div className="flex flex-wrap gap-1.5">
              {result.negativePrompt.split(",").map((tok, i) => (
                <span
                  key={i}
                  className="rounded-md border border-red-400/15 bg-red-500/[0.06] px-2 py-1 font-mono text-[11px] text-red-200/90"
                >
                  {tok.trim()}
                </span>
              ))}
            </div>
          )}
        </OutputCard>

        <OutputCard
          title="Microstock SEO Tags"
          subtitle="Title & keyword set"
          accentClass="from-accent-chatgpt/20 to-transparent"
          iconClass="text-accent-chatgpt"
          badge="Claude"
          loading={isRunning && !result}
          empty={!result}
          copyText={result ? `${result.seo.title}\n\n${keywordsCsv}` : ""}
        >
          {result && (
            <div className="space-y-4">
              <div>
                <p className="mb-1 text-[10px] uppercase tracking-wider text-slate-500">
                  Title
                </p>
                <p className="text-sm font-medium text-slate-100">
                  {result.seo.title}
                </p>
              </div>
              <div>
                <div className="mb-1.5 flex items-center justify-between">
                  <p className="text-[10px] uppercase tracking-wider text-slate-500">
                    Keywords
                  </p>
                  <span className="text-[10px] text-slate-500">
                    {result.seo.keywords.length} tags
                  </span>
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {result.seo.keywords.map((k) => (
                    <span key={k} className="keyword">
                      {k}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          )}
        </OutputCard>
      </section>

      <footer className="mt-2 border-t border-white/5 pt-6 text-center text-xs text-slate-500">
        Mocked pipeline · Replace{" "}
        <code className="font-mono text-slate-400">
          src/services/mockApi.js
        </code>{" "}
        with a real backend when ready.
      </footer>
    </div>
  );
}
