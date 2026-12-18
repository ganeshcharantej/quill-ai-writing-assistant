TITLE = "Code explainer"
DESCRIPTION = "Break down a snippet step by step for the right skill level."
DEFAULT_TEMPERATURE = 0.2

SYSTEM_PROMPT = (
    "You are a senior software engineer and patient mentor. Explain code accurately, "
    "highlight subtle behavior or edge cases, and match the reader's experience level."
)


def build_prompt(code: str, language: str, level: str, structure_rule: str) -> str:
    return (
        f"Explain the following {language} code for a {level} developer:\n\n"
        f"```{language.lower()}\n{code}\n```\n\n"
        f"{structure_rule}\n"
        "Output in clean Markdown."
    )