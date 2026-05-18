#!/usr/bin/env python3
"""
Example usage of the Construction Timelapse Prompt Generator.
Run this file to see sample outputs for various configurations.
"""

from construction_timelapse import ConstructionTimelapseGenerator


def example_basic():
    """Basic usage - generate a single 10s prompt."""
    print("=" * 80)
    print("EXAMPLE 1: Basic 10-second commercial building prompt")
    print("=" * 80)

    gen = ConstructionTimelapseGenerator(project_type="commercial", seed=101)
    prompt = gen.generate(duration="10s")
    print(prompt.to_full_prompt())
    print()


def example_all_durations():
    """Generate all three durations for the same project."""
    print("=" * 80)
    print("EXAMPLE 2: All durations for a skyscraper")
    print("=" * 80)

    gen = ConstructionTimelapseGenerator(project_type="skyscraper", seed=202)
    results = gen.generate_all_durations(materials=["steel", "glass"])

    for dur, prompt in results.items():
        print(f"\n--- {dur} ---")
        print(prompt.to_full_prompt())
        print()


def example_custom_subject():
    """Use a custom subject description."""
    print("=" * 80)
    print("EXAMPLE 3: Custom subject with specific materials")
    print("=" * 80)

    gen = ConstructionTimelapseGenerator(project_type="infrastructure", seed=303)
    prompt = gen.generate(
        duration="30s",
        subject="a sweeping cable-stayed bridge spanning a deep river gorge",
        materials=["concrete", "steel"],
        lighting="golden hour sunset, long shadows and rich amber tones",
    )
    print(prompt.to_full_prompt())
    print()


def example_compact_format():
    """Output in compact single-line format."""
    print("=" * 80)
    print("EXAMPLE 4: Compact format (for pasting into AI video tools)")
    print("=" * 80)

    gen = ConstructionTimelapseGenerator(project_type="residential", seed=404)
    prompt = gen.generate(duration="8s")
    print(prompt.to_compact())
    print()


def example_batch():
    """Generate multiple variations."""
    print("=" * 80)
    print("EXAMPLE 5: Batch of 3 variations (8s residential)")
    print("=" * 80)

    gen = ConstructionTimelapseGenerator(project_type="residential", seed=505)
    prompts = gen.generate_batch(count=3, duration="8s")

    for i, prompt in enumerate(prompts, 1):
        print(f"\n--- Variation {i} ---")
        print(prompt.to_compact())
    print()


def example_stage_sequence():
    """Generate a full construction stage series."""
    print("=" * 80)
    print("EXAMPLE 6: Full stage sequence (infrastructure, 10s each)")
    print("=" * 80)

    gen = ConstructionTimelapseGenerator(project_type="infrastructure", seed=606)
    series = gen.generate_stage_sequence(duration="10s")

    for i, prompt in enumerate(series, 1):
        print(f"\n--- Stage {i}: {prompt.construction_stage} ---")
        print(f"  Camera: {prompt.camera_movement}")
        print(f"  Sound:  {prompt.sound_design}")
    print()


if __name__ == "__main__":
    example_basic()
    example_all_durations()
    example_custom_subject()
    example_compact_format()
    example_batch()
    example_stage_sequence()
