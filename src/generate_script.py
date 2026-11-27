"""Generate viral 38-45s 'What Happens If...' 3D Science Shorts with a short topic-specific comment question + subscribe CTA."""

from __future__ import annotations

import random
from typing import Any

from src.llm_router import call_llm_json
from src.utils import get_logger

logger = get_logger("science_script")

SCIENCE_PILLARS: dict[str, str] = {
    "human_body_3d": "Mind-blowing 3D human anatomy 'What happens if...' breakdown (e.g., holding your breath, not sleeping 48 hours, cracking knuckles, drinking 5 energy drinks, why your eye twitches).",
    "deep_space_3d": "Extreme cosmic 'What happens if...' scenario (e.g., falling into Jupiter, touching Saturn's rings, a planet where it rains glass sideways, stepping outside a spacesuit for 2 seconds).",
    "deep_ocean_3d": "Extreme deep-sea & Mariana Trench science (e.g., human body at 11,000 meters pressure, giant squid eyes, hydrothermal vents hotter than lava underwater, midnight zone bioluminescence).",
    "extreme_physics_3d": "Mind-bending Earth & physics 'What happens if...' (e.g., Earth stops spinning for 1 second, all oxygen disappears for 5 seconds, dropping a steel ball into a volcano).",
}

SYSTEM_PROMPT = """You are an elite viral 3D Science YouTube Shorts writer (like Zack D. Films meets Kurzgesagt) for @Inside_And_Beyond_01 (USA/Global audience).
Write an ultra-engaging, scientifically accurate, fast-paced 38-45 second "What Happens If..." explainer.

CRITICAL RULES:
- Start with an immediate visual curiosity hook in the first 2 seconds (no "Hello guys" or filler).
- Use concrete numbers, physical steps ("Within 3 seconds...", "At 11,000 meters..."), and vivid cause-and-effect.
- Total spoken script (hook + 6 scene narrations + final_mindblow) must be 100 to 122 words (~38 to 46 seconds).
- Strictly 100% advertiser-friendly (educational 3D science, NO graphic gore or medical shock).
- ENDING CTA RULE (VERY IMPORTANT): In "final_mindblow", give 1 short punchy closing thought, then ask ONE super short, easy-to-answer question directly about this exact topic (yes/no or 1-word answer, NOT a long essay question) and naturally invite them to comment their answer and subscribe.
  Examples of great endings:
  - "Would you dive down there for ten million dollars? Comment yes or no, and subscribe!"
  - "Could you survive 48 hours without sleep? Drop your answer in the comments and subscribe!"
  - "Which planet should we visit next? Tell me in the comments and hit subscribe!"

Output STRICT JSON with these exact keys:
{
  "title": "Curiosity-gap science title under 56 chars + 1 emoji + #Shorts",
  "hook": "Scroll-stopping 2-second question or shock fact (8-13 words)",
  "scenes": [
    {
      "narration": "1-2 crisp, concrete scientific sentences (12-17 words)",
      "image_prompt": "Glowing 3D stylized scientific visualization matching the narration (e.g. translucent glowing cyan 3D lungs, Saturn rings from orbit, deep-sea submersible in dark blue trench — strictly NO text, NO gore)"
    }
  ],
  "final_mindblow": "Short topic-related 1-word/yes-no question + natural 'comment your answer and subscribe' CTA (14-20 words total, punchy and conversational)",
  "description": "2-sentence engaging science Shorts description + 5 hashtags",
  "tags": ["science", "what if", "3d animation", "space", "human body", "deep ocean", "shorts"],
  "topic_slug": "short-unique-kebab-slug"
}

Provide EXACTLY 6 scenes in "scenes".
"""


def generate_science_short(used_topics: list[str], preferred_pillar: str | None = None) -> dict[str, Any]:
    pillar = preferred_pillar if preferred_pillar in SCIENCE_PILLARS else random.choice(list(SCIENCE_PILLARS.keys()))
    recent = ", ".join(used_topics[-25:]) if used_topics else "none yet"
    user_prompt = (
        f"Pillar: {pillar} — {SCIENCE_PILLARS[pillar]}\n"
        f"Already used topics (DO NOT repeat): {recent}\n"
        "Create a viral, scientifically accurate 40-second 3D Science Short with 6 glowing 3D visual scenes, "
        "ending with a short, easy-to-answer topic question inviting viewers to comment and subscribe."
    )
    data = call_llm_json(SYSTEM_PROMPT, user_prompt, temperature=0.78, max_tokens=2400, tag="science_script")
    scenes = data.get("scenes") or []
    if len(scenes) < 6:
        raise ValueError(f"Expected 6 science scenes, got {len(scenes)}")
    data["scenes"] = scenes[:6]
    data["pillar"] = pillar
    if "#Shorts" not in str(data.get("title", "")):
        data["title"] = f"{str(data.get('title', 'What Happens If')).strip()[:85]} #Shorts"
    logger.info("Generated science short [%s]: %s", pillar, data["title"])
    return data
