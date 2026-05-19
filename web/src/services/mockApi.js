// Mock backend that simulates a 3-stage refinement pipeline:
//   1. Gemini   - expands the seed idea into a rich scene brief
//   2. ChatGPT  - turns the brief into an optimized master prompt + negative prompt
//   3. Claude   - distills the result into microstock SEO (title + keywords)

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const STYLE_FRAGMENTS = [
  "cinematic composition",
  "photorealistic detail",
  "soft volumetric lighting",
  "shallow depth of field",
  "rule-of-thirds framing",
  "natural color grading",
  "subtle film grain",
  "editorial quality",
];

const CAMERA_FRAGMENTS = [
  "shot on a 50mm prime lens at f/1.8",
  "medium close-up, eye-level perspective",
  "wide establishing shot, low angle",
  "shallow focus with creamy bokeh",
  "8K resolution, sharp micro-details",
];

const NEGATIVE_BASE = [
  "blurry",
  "lowres",
  "jpeg artifacts",
  "watermark",
  "logo",
  "text",
  "signature",
  "extra fingers",
  "extra limbs",
  "malformed hands",
  "deformed face",
  "mutated anatomy",
  "bad proportions",
  "asymmetric eyes",
  "oversaturated",
  "plastic skin",
  "AI artifacts",
  "duplicate subjects",
  "cropped head",
  "frame border",
  "lens flare ghosting",
  "banding",
  "noise",
  "out of focus background subject",
];

const STOPWORDS = new Set([
  "the",
  "a",
  "an",
  "of",
  "in",
  "on",
  "at",
  "and",
  "or",
  "with",
  "for",
  "to",
  "is",
  "are",
  "was",
  "were",
  "be",
  "this",
  "that",
  "it",
  "as",
  "by",
  "from",
]);

function tokenize(text) {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9\s-]/g, " ")
    .split(/\s+/)
    .filter((w) => w && w.length > 2 && !STOPWORDS.has(w));
}

function unique(arr) {
  return Array.from(new Set(arr));
}

function titleCase(s) {
  return s
    .split(" ")
    .map((w) => (w.length ? w[0].toUpperCase() + w.slice(1) : w))
    .join(" ");
}

// --- Stage 1: Gemini -----------------------------------------------------
async function runGemini(idea, onProgress) {
  onProgress?.({ stage: "gemini", status: "running", progress: 0.1 });
  await sleep(700);
  onProgress?.({ stage: "gemini", status: "running", progress: 0.5 });
  await sleep(700);

  const tokens = tokenize(idea);
  const subject = tokens.slice(0, 6).join(" ") || "the subject";
  const brief = {
    scene: `A ${subject} captured with ${pick(CAMERA_FRAGMENTS)}.`,
    mood: "calm, aspirational, commercially appealing",
    palette: "muted earth tones with a single accent highlight",
    styleNotes: pickMany(STYLE_FRAGMENTS, 4),
    raw: idea.trim(),
  };

  onProgress?.({ stage: "gemini", status: "done", progress: 1 });
  return brief;
}

// --- Stage 2: ChatGPT ----------------------------------------------------
async function runChatGPT(brief, onProgress) {
  onProgress?.({ stage: "chatgpt", status: "running", progress: 0.15 });
  await sleep(800);
  onProgress?.({ stage: "chatgpt", status: "running", progress: 0.6 });
  await sleep(700);

  const masterPrompt = [
    brief.scene,
    `Mood: ${brief.mood}.`,
    `Color palette: ${brief.palette}.`,
    `Style: ${brief.styleNotes.join(", ")}.`,
    "High commercial value, isolated subject focus, clean negative space for typography.",
    "Award-winning stock photography, ultra-detailed, professional studio finish.",
  ].join(" ");

  const negativePrompt = unique([
    ...NEGATIVE_BASE,
    "people in background",
    "busy composition",
    "harsh shadows",
    "overexposed highlights",
  ]).join(", ");

  onProgress?.({ stage: "chatgpt", status: "done", progress: 1 });
  return { masterPrompt, negativePrompt };
}

// --- Stage 3: Claude -----------------------------------------------------
async function runClaude(idea, brief, prompts, onProgress) {
  onProgress?.({ stage: "claude", status: "running", progress: 0.2 });
  await sleep(700);
  onProgress?.({ stage: "claude", status: "running", progress: 0.7 });
  await sleep(600);

  const ideaTokens = tokenize(idea);
  const styleTokens = brief.styleNotes.flatMap((s) => tokenize(s));
  const baseKeywords = unique([
    ...ideaTokens,
    ...styleTokens,
    "stock photo",
    "commercial use",
    "high resolution",
    "concept",
    "background",
    "copy space",
    "isolated",
    "lifestyle",
    "modern",
    "minimal",
    "professional",
    "editorial",
    "authentic",
    "vibrant",
    "closeup",
    "bokeh",
    "natural light",
    "cinematic",
    "aspirational",
  ])
    .slice(0, 49)
    .map((k) => k.replace(/-/g, " "));

  const subject = titleCase(ideaTokens.slice(0, 5).join(" ") || "Concept");
  const title = `${subject} | High-Resolution Microstock Concept with Copy Space`;

  onProgress?.({ stage: "claude", status: "done", progress: 1 });
  return { title, keywords: baseKeywords };
}

function pick(arr) {
  return arr[Math.floor(Math.random() * arr.length)];
}

function pickMany(arr, n) {
  const copy = [...arr];
  const out = [];
  for (let i = 0; i < n && copy.length; i++) {
    const idx = Math.floor(Math.random() * copy.length);
    out.push(copy.splice(idx, 1)[0]);
  }
  return out;
}

/**
 * Run the full mocked pipeline.
 * @param {string} idea - User-supplied seed idea
 * @param {(event: {stage: 'gemini'|'chatgpt'|'claude', status: 'running'|'done', progress: number}) => void} onProgress
 */
export async function refinePrompt(idea, onProgress) {
  if (!idea || !idea.trim()) {
    throw new Error("Please provide an idea to refine.");
  }

  const brief = await runGemini(idea, onProgress);
  const prompts = await runChatGPT(brief, onProgress);
  const seo = await runClaude(idea, brief, prompts, onProgress);

  return {
    masterPrompt: prompts.masterPrompt,
    negativePrompt: prompts.negativePrompt,
    seo,
  };
}

export const PIPELINE_STAGES = [
  {
    id: "gemini",
    label: "Gemini",
    role: "Scene Brief",
    description: "Expands your seed idea into a rich, structured scene brief.",
    color: "accent-gemini",
  },
  {
    id: "chatgpt",
    label: "ChatGPT",
    role: "Prompt Engineer",
    description: "Crafts the master prompt and anti-artifact negative prompt.",
    color: "accent-chatgpt",
  },
  {
    id: "claude",
    label: "Claude",
    role: "SEO Editor",
    description: "Distills the result into microstock title and keyword tags.",
    color: "accent-claude",
  },
];
