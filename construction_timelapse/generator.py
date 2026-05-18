"""
Core prompt generator for construction timelapse videos.
Generates 8-second, 10-second, and 30-second prompts with full cinematic detail.
"""

import random
from dataclasses import dataclass, field
from typing import Optional

from .config import (
    CAMERA_MOVEMENTS,
    MATERIAL_PHYSICS,
    CONSTRUCTION_STAGES,
    SOUND_DESIGN,
    NEGATIVE_PROMPTS,
)


@dataclass
class PromptOutput:
    """Structured output from the prompt generator."""

    duration: str
    main_prompt: str
    camera_movement: str
    material_details: str
    construction_stage: str
    sound_design: str
    negative_prompt: str
    metadata: dict = field(default_factory=dict)

    def to_full_prompt(self) -> str:
        """Combine all elements into a single copy-paste ready prompt."""
        sections = [
            f"[DURATION: {self.duration}]",
            "",
            f"[VISUAL PROMPT]",
            self.main_prompt,
            "",
            f"[CAMERA]",
            self.camera_movement,
            "",
            f"[MATERIAL PHYSICS]",
            self.material_details,
            "",
            f"[CONSTRUCTION STAGE]",
            self.construction_stage,
            "",
            f"[SOUND DESIGN]",
            self.sound_design,
            "",
            f"[NEGATIVE PROMPT]",
            self.negative_prompt,
        ]
        return "\n".join(sections)

    def to_compact(self) -> str:
        """Single-line prompt for tools that need compact input."""
        return (
            f"{self.main_prompt} "
            f"Camera: {self.camera_movement}. "
            f"Materials: {self.material_details}. "
            f"Stage: {self.construction_stage}. "
            f"Audio: {self.sound_design}. "
            f"--neg {self.negative_prompt}"
        )


class ConstructionTimelapseGenerator:
    """
    Reusable prompt generator for viral construction timelapse videos.

    Supports 8-second, 10-second, and 30-second durations with configurable:
    - Project type (residential, commercial, infrastructure, skyscraper)
    - Materials focus
    - Lighting/time of day
    - Weather conditions
    - Visual style
    """

    DURATIONS = ("8s", "10s", "30s")

    LIGHTING_OPTIONS = [
        "golden hour sunrise, warm orange light raking across surfaces",
        "golden hour sunset, long shadows and rich amber tones",
        "harsh midday sun, high contrast with deep shadows",
        "overcast diffused light, soft shadows and even illumination",
        "blue hour twilight, construction lights glowing warm against cool sky",
        "dramatic storm light, dark clouds with bright patch illuminating site",
        "early morning mist, volumetric light rays through scaffolding",
        "night construction, powerful LED floods creating sharp pools of light",
    ]

    WEATHER_OPTIONS = [
        "clear sky, crisp visibility",
        "scattered clouds, dynamic sky",
        "light rain, wet reflective surfaces",
        "heavy overcast, moody atmosphere",
        "morning fog lifting gradually",
        "dust haze from active earthwork",
        "snow dusting on steel and concrete",
        "post-rain, puddles reflecting structure",
    ]

    VISUAL_STYLES = [
        "photorealistic, 8K resolution, cinematic color grading",
        "hyper-detailed documentary style, natural colors, sharp focus",
        "cinematic film look, anamorphic lens, subtle lens breathing",
        "IMAX quality, extreme dynamic range, vivid but natural colors",
        "drone photography style, crisp wide-angle, vibrant saturation",
        "architectural visualization quality, clean lines, perfect exposure",
    ]

    def __init__(
        self,
        project_type: str = "commercial",
        seed: Optional[int] = None,
    ):
        """
        Initialize the generator.

        Args:
            project_type: One of 'residential', 'commercial', 'infrastructure', 'skyscraper'
            seed: Optional random seed for reproducible outputs
        """
        if project_type not in CONSTRUCTION_STAGES:
            raise ValueError(
                f"project_type must be one of {list(CONSTRUCTION_STAGES.keys())}"
            )
        self.project_type = project_type
        self.rng = random.Random(seed)

    def _pick(self, options: list) -> str:
        """Pick a random item from a list."""
        return self.rng.choice(options)

    def _pick_n(self, options: list, n: int) -> list:
        """Pick n random items from a list without repeats."""
        n = min(n, len(options))
        return self.rng.sample(options, n)

    def _build_material_description(
        self, materials: Optional[list[str]] = None
    ) -> str:
        """Build a rich material physics description."""
        available = list(MATERIAL_PHYSICS.keys())
        if materials:
            chosen = [m for m in materials if m in available]
            if not chosen:
                chosen = self._pick_n(available, 2)
        else:
            chosen = self._pick_n(available, 2)

        descriptions = []
        for mat in chosen:
            props = MATERIAL_PHYSICS[mat]
            prop_key = self._pick(list(props.keys()))
            descriptions.append(f"{mat} ({prop_key}): {props[prop_key]}")

        return "; ".join(descriptions)

    def _build_construction_stage(
        self, duration: str, stage_index: Optional[int] = None
    ) -> str:
        """Build construction stage description appropriate for duration."""
        stages = CONSTRUCTION_STAGES[self.project_type]

        if duration == "8s":
            # Single stage focus
            idx = stage_index if stage_index is not None else self.rng.randint(0, len(stages) - 1)
            return f"Single stage focus: {stages[idx]}"
        elif duration == "10s":
            # Two consecutive stages transitioning
            idx = stage_index if stage_index is not None else self.rng.randint(0, len(stages) - 2)
            return f"Transition from '{stages[idx]}' to '{stages[idx + 1]}'"
        else:
            # 30s: Multi-stage progression
            if stage_index is not None:
                start = min(stage_index, len(stages) - 4)
                selected = stages[start : start + 4]
            else:
                start = self.rng.randint(0, max(0, len(stages) - 4))
                selected = stages[start : start + 4]
            stage_str = " -> ".join(selected)
            return f"Multi-stage progression: {stage_str}"

    def _build_sound_design(self, duration: str) -> str:
        """Build sound design description scaled to duration."""
        layers = []

        # Always include ambient base
        layers.append(self._pick(SOUND_DESIGN["ambient"]))

        if duration in ("10s", "30s"):
            layers.append(self._pick(SOUND_DESIGN["machinery"]))
            layers.append(self._pick(SOUND_DESIGN["materials"]))

        if duration == "30s":
            layers.append(self._pick(SOUND_DESIGN["human"]))
            layers.append(self._pick(SOUND_DESIGN["cinematic"]))

        return " | ".join(layers)

    def _build_negative_prompt(self, duration: str) -> str:
        """Build negative prompt with more detail for longer durations."""
        categories = list(NEGATIVE_PROMPTS.keys())

        if duration == "8s":
            picks_per_cat = 1
            cats_to_use = self._pick_n(categories, 3)
        elif duration == "10s":
            picks_per_cat = 2
            cats_to_use = self._pick_n(categories, 3)
        else:
            picks_per_cat = 2
            cats_to_use = categories  # Use all for 30s

        negatives = []
        for cat in cats_to_use:
            items = self._pick_n(NEGATIVE_PROMPTS[cat], picks_per_cat)
            negatives.extend(items)

        return ", ".join(negatives)

    def _build_main_prompt(
        self,
        duration: str,
        lighting: str,
        weather: str,
        style: str,
        subject: Optional[str] = None,
    ) -> str:
        """Build the main visual prompt text."""
        project_labels = {
            "residential": "a modern residential home",
            "commercial": "a multi-story commercial building",
            "infrastructure": "a major infrastructure project (bridge/highway)",
            "skyscraper": "a towering glass-and-steel skyscraper",
        }
        subj = subject or project_labels[self.project_type]

        if duration == "8s":
            return (
                f"Cinematic construction timelapse of {subj}, "
                f"{style}, {lighting}, {weather}, "
                f"rapid timelapse showing visible progress, "
                f"workers and machinery in coordinated motion, "
                f"photorealistic physically accurate materials"
            )
        elif duration == "10s":
            return (
                f"Cinematic construction timelapse of {subj}, "
                f"{style}, {lighting}, {weather}, "
                f"smooth accelerated timelapse capturing a key transition phase, "
                f"cranes swinging loads into position, workers in synchronized flow, "
                f"dust and particle effects catching the light, "
                f"photorealistic physically accurate materials and engineering detail"
            )
        else:
            return (
                f"Epic cinematic construction timelapse of {subj}, "
                f"{style}, {lighting} transitioning through time of day, {weather}, "
                f"comprehensive build sequence from early stages through completion, "
                f"dynamic interplay of heavy machinery, skilled workers, and rising structure, "
                f"volumetric dust and atmospheric particles catching shifting light, "
                f"day-night cycle visible in sky, construction lights activating at dusk, "
                f"photorealistic physically accurate materials, engineering precision, "
                f"viral social media quality, deeply satisfying progression"
            )

    def generate(
        self,
        duration: str = "10s",
        materials: Optional[list[str]] = None,
        lighting: Optional[str] = None,
        weather: Optional[str] = None,
        style: Optional[str] = None,
        stage_index: Optional[int] = None,
        subject: Optional[str] = None,
    ) -> PromptOutput:
        """
        Generate a complete construction timelapse prompt.

        Args:
            duration: '8s', '10s', or '30s'
            materials: List of materials to feature (e.g., ['concrete', 'steel'])
            lighting: Override lighting description
            weather: Override weather description
            style: Override visual style
            stage_index: Specific construction stage index to focus on
            subject: Custom subject description override

        Returns:
            PromptOutput with all prompt components
        """
        if duration not in self.DURATIONS:
            raise ValueError(f"duration must be one of {self.DURATIONS}")

        # Select or use overrides
        _lighting = lighting or self._pick(self.LIGHTING_OPTIONS)
        _weather = weather or self._pick(self.WEATHER_OPTIONS)
        _style = style or self._pick(self.VISUAL_STYLES)
        _camera = self._pick(CAMERA_MOVEMENTS[duration])

        main_prompt = self._build_main_prompt(duration, _lighting, _weather, _style, subject)
        material_details = self._build_material_description(materials)
        construction_stage = self._build_construction_stage(duration, stage_index)
        sound_design = self._build_sound_design(duration)
        negative_prompt = self._build_negative_prompt(duration)

        return PromptOutput(
            duration=duration,
            main_prompt=main_prompt,
            camera_movement=_camera,
            material_details=material_details,
            construction_stage=construction_stage,
            sound_design=sound_design,
            negative_prompt=negative_prompt,
            metadata={
                "project_type": self.project_type,
                "lighting": _lighting,
                "weather": _weather,
                "style": _style,
            },
        )

    def generate_all_durations(self, **kwargs) -> dict[str, PromptOutput]:
        """Generate prompts for all three durations with the same parameters."""
        results = {}
        for dur in self.DURATIONS:
            results[dur] = self.generate(duration=dur, **kwargs)
        return results

    def generate_batch(
        self,
        count: int = 5,
        duration: str = "10s",
        **kwargs,
    ) -> list[PromptOutput]:
        """Generate multiple unique prompts for the same duration."""
        return [self.generate(duration=duration, **kwargs) for _ in range(count)]

    def generate_stage_sequence(
        self,
        duration: str = "10s",
        **kwargs,
    ) -> list[PromptOutput]:
        """Generate one prompt per construction stage for a complete series."""
        stages = CONSTRUCTION_STAGES[self.project_type]
        results = []
        for i in range(len(stages)):
            results.append(self.generate(duration=duration, stage_index=i, **kwargs))
        return results
