TITLE = "Blog post"
DESCRIPTION = "Turn a topic and target audience into a structured article draft."
DEFAULT_TEMPERATURE = 0.8

SYSTEM_PROMPT = (
    "You are an experienced editorial writer. Write clear, engaging, well-structured "
    "blog posts in Markdown without fluff or filler phrases."
)


def build_prompt(topic: str, audience: str, tone: str, word_count: int, keywords: str, structure_rule: str) -> str:
    return (
        f"Write a blog post about: {topic}\n"
        f"Target audience: {audience}\n"
        f"Tone: {tone}\n"
        f"Target word count: ~{word_count} words\n"
        f"Keywords to include naturally: {keywords or 'None'}\n"
        f"{structure_rule}\n"
        "Output in clean Markdown."
    )