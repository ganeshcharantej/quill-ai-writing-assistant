TITLE = "Email draft"
DESCRIPTION = "Draft a clear, concise email tailored to your recipient and tone."
DEFAULT_TEMPERATURE = 0.5

SYSTEM_PROMPT = (
    "You are an executive communications assistant. Write clear, concise, ready-to-send "
    "emails with an appropriate subject line in Markdown."
)


def build_prompt(purpose: str, recipient: str, tone: str, key_points: str, structure_rule: str) -> str:
    return (
        f"Draft an email for this purpose: {purpose}\n"
        f"Recipient: {recipient}\n"
        f"Tone: {tone}\n"
        f"Key points to cover:\n{key_points}\n"
        f"{structure_rule}\n"
        "Include a concise Subject line at the top. Output in clean Markdown."
    )