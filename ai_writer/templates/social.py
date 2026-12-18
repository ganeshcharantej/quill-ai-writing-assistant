TITLE = "Social post"
DESCRIPTION = "Craft platform-native posts ready to publish."
DEFAULT_TEMPERATURE = 1.0

SYSTEM_PROMPT = (
    "You are a social media strategist. Write crisp, human-sounding posts that fit "
    "the platform's native rhythm and avoid cringe buzzwords."
)


def build_prompt(platform: str, topic: str, tone: str, include_hashtags: bool, include_emojis: bool, structure_rule: str) -> str:
    hashtags = "Include 3–5 relevant hashtags." if include_hashtags else "Do not include hashtags."
    emojis = "Use restrained, purposeful emojis." if include_emojis else "Do not use emojis."
    return (
        f"Write a {platform} post about: {topic}\n"
        f"Tone: {tone}\n"
        f"{hashtags} {emojis}\n"
        f"{structure_rule}\n"
        "Output in clean Markdown."
    )