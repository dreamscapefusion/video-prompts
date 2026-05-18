#!/usr/bin/env python3
"""
CLI tool for generating construction timelapse video prompts.

Usage:
    python generate.py                          # Quick 10s prompt, commercial project
    python generate.py --duration 30s           # Epic 30s prompt
    python generate.py --type skyscraper --duration 8s
    python generate.py --all-durations          # Generate 8s, 10s, and 30s at once
    python generate.py --batch 5                # Generate 5 variations
    python generate.py --series                 # Full stage-by-stage series
    python generate.py --compact                # Single-line output format
    python generate.py --materials concrete steel --subject "a brutalist concrete museum"
    python generate.py --seed 42                # Reproducible output
"""

import argparse
import json
import sys

from construction_timelapse import ConstructionTimelapseGenerator


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate viral construction timelapse video prompts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --duration 8s --type residential
  %(prog)s --duration 30s --type skyscraper --materials steel glass
  %(prog)s --all-durations --type commercial
  %(prog)s --batch 10 --duration 10s
  %(prog)s --series --type infrastructure --compact
  %(prog)s --subject "a curved pedestrian bridge over a river" --duration 30s
        """,
    )

    # Core options
    parser.add_argument(
        "--duration",
        choices=["8s", "10s", "30s"],
        default="10s",
        help="Video duration (default: 10s)",
    )
    parser.add_argument(
        "--type",
        choices=["residential", "commercial", "infrastructure", "skyscraper"],
        default="commercial",
        help="Construction project type (default: commercial)",
    )
    parser.add_argument(
        "--materials",
        nargs="+",
        choices=["concrete", "steel", "wood", "glass", "brick", "earth"],
        help="Materials to feature in the prompt",
    )
    parser.add_argument(
        "--subject",
        type=str,
        help="Custom subject description (overrides --type label)",
    )

    # Generation modes
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--all-durations",
        action="store_true",
        help="Generate prompts for all three durations (8s, 10s, 30s)",
    )
    mode_group.add_argument(
        "--batch",
        type=int,
        metavar="N",
        help="Generate N unique prompt variations",
    )
    mode_group.add_argument(
        "--series",
        action="store_true",
        help="Generate one prompt per construction stage",
    )

    # Output options
    parser.add_argument(
        "--compact",
        action="store_true",
        help="Output single-line compact format instead of structured sections",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="json_output",
        help="Output as JSON",
    )

    # Reproducibility
    parser.add_argument(
        "--seed",
        type=int,
        help="Random seed for reproducible results",
    )

    # Overrides
    parser.add_argument("--lighting", type=str, help="Custom lighting description")
    parser.add_argument("--weather", type=str, help="Custom weather description")
    parser.add_argument("--style", type=str, help="Custom visual style description")
    parser.add_argument(
        "--stage",
        type=int,
        metavar="INDEX",
        help="Specific construction stage index (0-based)",
    )

    return parser.parse_args()


def format_output(prompt_output, compact=False, json_output=False):
    """Format a PromptOutput for display."""
    if json_output:
        return json.dumps(
            {
                "duration": prompt_output.duration,
                "main_prompt": prompt_output.main_prompt,
                "camera_movement": prompt_output.camera_movement,
                "material_details": prompt_output.material_details,
                "construction_stage": prompt_output.construction_stage,
                "sound_design": prompt_output.sound_design,
                "negative_prompt": prompt_output.negative_prompt,
                "metadata": prompt_output.metadata,
            },
            indent=2,
        )
    elif compact:
        return prompt_output.to_compact()
    else:
        return prompt_output.to_full_prompt()


def print_separator():
    print("\n" + "=" * 80 + "\n")


def main():
    args = parse_args()

    # Initialize generator
    gen = ConstructionTimelapseGenerator(
        project_type=args.type,
        seed=args.seed,
    )

    # Common kwargs
    kwargs = {}
    if args.materials:
        kwargs["materials"] = args.materials
    if args.lighting:
        kwargs["lighting"] = args.lighting
    if args.weather:
        kwargs["weather"] = args.weather
    if args.style:
        kwargs["style"] = args.style
    if args.stage is not None:
        kwargs["stage_index"] = args.stage
    if args.subject:
        kwargs["subject"] = args.subject

    # Generate based on mode
    if args.all_durations:
        results = gen.generate_all_durations(**kwargs)
        if args.json_output:
            combined = {
                dur: json.loads(format_output(p, json_output=True))
                for dur, p in results.items()
            }
            print(json.dumps(combined, indent=2))
        else:
            for i, (dur, prompt) in enumerate(results.items()):
                if i > 0:
                    print_separator()
                print(format_output(prompt, compact=args.compact))

    elif args.batch:
        results = gen.generate_batch(count=args.batch, duration=args.duration, **kwargs)
        if args.json_output:
            combined = [
                json.loads(format_output(p, json_output=True)) for p in results
            ]
            print(json.dumps(combined, indent=2))
        else:
            for i, prompt in enumerate(results):
                if i > 0:
                    print_separator()
                print(f"--- Variation {i + 1}/{args.batch} ---\n")
                print(format_output(prompt, compact=args.compact))

    elif args.series:
        results = gen.generate_stage_sequence(duration=args.duration, **kwargs)
        if args.json_output:
            combined = [
                json.loads(format_output(p, json_output=True)) for p in results
            ]
            print(json.dumps(combined, indent=2))
        else:
            for i, prompt in enumerate(results):
                if i > 0:
                    print_separator()
                print(f"--- Stage {i + 1}/{len(results)} ---\n")
                print(format_output(prompt, compact=args.compact))

    else:
        # Single prompt
        result = gen.generate(duration=args.duration, **kwargs)
        print(format_output(result, compact=args.compact, json_output=args.json_output))


if __name__ == "__main__":
    main()
