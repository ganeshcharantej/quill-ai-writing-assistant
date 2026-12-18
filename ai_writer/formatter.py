"""Output formatting: structure instructions for the model, and format conversion.

The model always writes Markdown. We convert the finished text to the format
the person picked, so changing format never needs a new API call.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

import markdown as md_lib

FORMATS = {"markdown": "Markdown", "plain": "Plain text", "html": "HTML"}
FILE_EXTENSIONS = {"markdown": "md", "plain": "txt", "html": "html"}

STRUCTURES = {
    "auto": "Let the model decide",
    "headings": "Headings and short paragraphs",
    "bullets": "Mostly bullet points",
    "paragraphs": "Paragraphs only",
}

_STRUCTURE_RULES = {
    "auto": "",
    "headings": "Structure: use clear headings and short paragraphs.",
    "bullets": "Structure: prefer concise bullet points over long paragraphs.",
    "paragraphs": "Structure: write in plain paragraphs only. No headings, no bullet lists.",
}


@dataclass(frozen=True)
class OutputOptions:
    format: str = "markdown"
    structure: str = "auto"

    def __post_init__(self) -> None:
        if self.format not in FORMATS:
            raise ValueError(f"Unknown format: {self.format}")
        if self.structure not in STRUCTURES:
            raise ValueError(f"Unknown structure: {self.structure}")


def structure_instruction(structure: str) -> str:
    return _STRUCTURE_RULES.get(structure, "")


def to_plain(md: str) -> str:
    """Strip common Markdown syntax to produce readable plain text."""
    text = re.sub(r"```[\s\S]*?```", lambda m: m.group(0).strip("`"), md)
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\*(.*?)\*", r"\1", text)
    text = re.sub(r"`(.*?)`", r"\1", text)
    text = re.sub(r"\[(.*?)\]\((.*?)\)", r"\1 (\2)", text)
    return text.strip()


def to_html(md: str) -> str:
    """Convert Markdown to clean HTML."""
    return md_lib.markdown(md, extensions=["fenced_code", "tables"])


def format_output(md_text: str, output_format: str) -> str:
    if output_format == "markdown":
        return md_text
    if output_format == "plain":
        return to_plain(md_text)
    if output_format == "html":
        return to_html(md_text)
    raise ValueError(f"Unknown format: {output_format}")