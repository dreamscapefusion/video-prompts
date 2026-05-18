# Construction Timelapse Prompt Generator

A reusable Python tool for generating detailed, viral-ready prompts for AI-generated construction timelapse videos. Supports **8-second**, **10-second**, and **30-second** durations with comprehensive control over every creative dimension.

## Features

- **3 Duration Modes** — 8s (quick hit), 10s (key moment), 30s (epic narrative)
- **Camera Movement** — Duration-appropriate cinematography (drone, crane, orbital, tracking)
- **Material Physics** — Realistic descriptions of concrete, steel, wood, glass, brick, earth
- **Construction Stages** — Step-by-step progression for residential, commercial, infrastructure, skyscraper
- **Sound Design** — Layered audio: ambient, machinery, materials, human, cinematic
- **Negative Prompts** — Quality guards against visual artifacts, physics errors, and content issues
- **Batch & Series Generation** — Multiple variations or full stage-by-stage sequences
- **Reproducible Output** — Seed-based randomness for consistent results
- **JSON Export** — Machine-readable output for pipeline integration

## Quick Start

```bash
# Generate a single 10-second commercial building prompt
python generate.py

# 30-second skyscraper with specific materials
python generate.py --duration 30s --type skyscraper --materials steel glass

# All three durations at once
python generate.py --all-durations --type infrastructure

# Compact single-line format (for pasting into AI tools)
python generate.py --compact --duration 8s

# JSON output for automation
python generate.py --json --duration 10s

# Batch of 5 unique variations
python generate.py --batch 5 --duration 10s --type residential

# Full construction stage series
python generate.py --series --type skyscraper --duration 10s

# Custom subject
python generate.py --subject "a curved pedestrian bridge over a river" --duration 30s

# Reproducible with seed
python generate.py --seed 42 --duration 8s
```

## Python API

```python
from construction_timelapse import ConstructionTimelapseGenerator

# Initialize
gen = ConstructionTimelapseGenerator(project_type="skyscraper", seed=42)

# Single prompt
prompt = gen.generate(duration="10s", materials=["steel", "glass"])
print(prompt.to_full_prompt())   # Structured sections
print(prompt.to_compact())       # Single-line

# All durations
results = gen.generate_all_durations()
for dur, p in results.items():
    print(f"{dur}: {p.to_compact()}")

# Batch variations
variations = gen.generate_batch(count=5, duration="8s")

# Stage-by-stage series
series = gen.generate_stage_sequence(duration="10s")
```

## Output Format

### Structured (default)

```
[DURATION: 10s]

[VISUAL PROMPT]
Cinematic construction timelapse of a multi-story commercial building...

[CAMERA]
drone flyover transitioning to ground-level push-in

[MATERIAL PHYSICS]
concrete (pouring): wet concrete flowing with viscous fluid dynamics...

[CONSTRUCTION STAGE]
Transition from 'structural steel erection' to 'concrete floor deck pouring'

[SOUND DESIGN]
wind whistling through open steel framework | hydraulic pump whirring...

[NEGATIVE PROMPT]
blurry, floating objects defying gravity, flickering or strobing...
```

### Compact (single-line for AI tools)

```
Cinematic construction timelapse of... Camera: drone flyover... Materials: concrete... Stage: Transition... Audio: wind... --neg blurry, flickering...
```

## Project Types

| Type | Description | Stages |
|------|-------------|--------|
| `residential` | Modern home construction | 9 stages |
| `commercial` | Multi-story office/retail | 9 stages |
| `infrastructure` | Bridge/highway/tunnel | 9 stages |
| `skyscraper` | High-rise glass & steel | 9 stages |

## Materials Library

| Material | Properties Available |
|----------|---------------------|
| `concrete` | pouring, curing, texture, weight |
| `steel` | welding, lifting, bolting, texture |
| `wood` | framing, cutting, nailing, texture |
| `glass` | installation, reflection, transparency, texture |
| `brick` | laying, mortar, stacking, texture |
| `earth` | excavation, compaction, grading, texture |

## CLI Options

```
--duration {8s,10s,30s}       Video duration (default: 10s)
--type {residential,commercial,infrastructure,skyscraper}
                              Project type (default: commercial)
--materials [...]             Materials to feature
--subject TEXT                Custom subject description
--all-durations               Generate 8s, 10s, and 30s
--batch N                     Generate N variations
--series                      One prompt per construction stage
--compact                     Single-line output
--json                        JSON output
--seed INT                    Random seed
--lighting TEXT               Custom lighting override
--weather TEXT                Custom weather override
--style TEXT                  Custom visual style override
--stage INDEX                 Specific stage index (0-based)
```

## File Structure

```
video-prompts/
├── README.md
├── generate.py                        # CLI entry point
├── examples.py                        # Usage examples
└── construction_timelapse/
    ├── __init__.py                    # Package exports
    ├── config.py                      # All data: cameras, materials, stages, sound, negatives
    └── generator.py                   # Core ConstructionTimelapseGenerator class
```

## Tips for Viral Construction Timelapses

1. **8s** — Focus on a single satisfying moment (pouring, welding, crane lift)
2. **10s** — Show a clear before/after transition between two stages
3. **30s** — Tell the full story: foundation to finished building
4. Use `--materials steel glass` for dramatic reflections
5. Golden hour lighting always wins engagement
6. The `--series` flag creates a coherent multi-video content series
7. Use `--seed` to iterate on prompts you like without losing the base
