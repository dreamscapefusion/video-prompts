import React, { useState } from "react";

function CopyButton({ text, label = "Copy" }) {
  const [copied, setCopied] = useState(false);

  const handleCopy = async () => {
    if (!text) return;
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch {
      // ignore
    }
  };

  return (
    <button
      type="button"
      onClick={handleCopy}
      disabled={!text}
      className="btn-ghost disabled:cursor-not-allowed disabled:opacity-40"
    >
      {copied ? (
        <>
          <svg
            xmlns="http://www.w3.org/2000/svg"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2.5"
            strokeLinecap="round"
            strokeLinejoin="round"
            className="h-3.5 w-3.5"
          >
            <polyline points="20 6 9 17 4 12" />
          </svg>
          Copied
        </>
      ) : (
        <>
          <svg
            xmlns="http://www.w3.org/2000/svg"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
            className="h-3.5 w-3.5"
          >
            <rect x="9" y="9" width="13" height="13" rx="2" ry="2" />
            <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" />
          </svg>
          {label}
        </>
      )}
    </button>
  );
}

function Skeleton() {
  return (
    <div className="space-y-2">
      <div className="skeleton h-3 w-11/12" />
      <div className="skeleton h-3 w-10/12" />
      <div className="skeleton h-3 w-9/12" />
      <div className="skeleton h-3 w-8/12" />
    </div>
  );
}

export default function OutputCard({
  title,
  subtitle,
  accentClass,
  iconClass,
  badge,
  loading,
  empty,
  copyText,
  children,
}) {
  return (
    <section className="card flex h-full flex-col overflow-hidden">
      <div
        className={`flex items-start justify-between gap-3 border-b border-white/5 bg-gradient-to-r ${accentClass} px-5 py-4`}
      >
        <div className="flex items-start gap-3">
          <div
            className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-lg border border-white/10 bg-white/5 text-white ${iconClass}`}
          >
            {/* Decorative dot */}
            <span className="h-2.5 w-2.5 rounded-full bg-current" />
          </div>
          <div className="min-w-0">
            <h2 className="truncate text-sm font-semibold text-white">
              {title}
            </h2>
            {subtitle && (
              <p className="text-xs text-slate-300/80">{subtitle}</p>
            )}
          </div>
        </div>
        <div className="flex shrink-0 items-center gap-2">
          {badge && <span className="chip">{badge}</span>}
          <CopyButton text={copyText} />
        </div>
      </div>

      <div className="flex-1 px-5 py-4 text-sm leading-relaxed text-slate-300">
        {loading ? (
          <Skeleton />
        ) : empty ? (
          <p className="text-sm text-slate-500">
            Run the pipeline to populate this card.
          </p>
        ) : (
          children
        )}
      </div>
    </section>
  );
}
