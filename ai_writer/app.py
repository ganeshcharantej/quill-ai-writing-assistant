from __future__ import annotations

import streamlit as st

import config
from formatter import FILE_EXTENSIONS, FORMATS, STRUCTURES, format_output, structure_instruction
from providers import get_provider
from templates import TASKS

st.set_page_config(page_title="Quill — AI Writing Assistant", layout="wide")

# Match Quill's warm off-white palette & subtle 1px borders
st.markdown(
    """
    <style>
      .block-container { padding-top: 2rem; max-width: 1200px; }
      h1, h2, h3 { color: #141413; font-family: Georgia, serif; }
      .stButton > button[kind="primary"] {
        background-color: #C2410C; border-color: #C2410C;
      }
      .stButton > button[kind="primary"]:hover {
        background-color: #9A3412; border-color: #9A3412;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Sidebar ---
with st.sidebar:
    st.markdown("## Quill")
    task_id = st.radio(
        "Writing task",
        options=list(TASKS.keys()),
        format_func=lambda k: TASKS[k].TITLE,
    )
    task = TASKS[task_id]

    st.divider()
    st.markdown("### Settings")

    provider_id = st.segmented_control(
        "Provider",
        options=list(config.PROVIDERS.keys()),
        default=config.DEFAULT_PROVIDER,
        format_func=lambda k: config.PROVIDERS[k].label,
    ) or config.DEFAULT_PROVIDER

    model = st.selectbox("Model", options=config.models_for(provider_id))

    preset = st.selectbox("Creativity preset", options=config.PRESET_CHOICES)
    if preset == config.TASK_DEFAULT:
        default_temp = task.DEFAULT_TEMPERATURE
    elif preset in config.TEMPERATURE_PRESETS:
        default_temp = config.TEMPERATURE_PRESETS[preset]
    else:
        default_temp = task.DEFAULT_TEMPERATURE

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=config.PROVIDERS[provider_id].max_temperature,
        value=float(default_temp),
        step=0.05,
        disabled=(preset != config.CUSTOM and preset != config.TASK_DEFAULT),
    )

    structure = st.selectbox(
        "Structure",
        options=list(STRUCTURES.keys()),
        format_func=lambda k: STRUCTURES[k],
    )

# --- Header ---
st.title(task.TITLE)
st.caption(task.DESCRIPTION)

col_form, col_out = st.columns([1, 1.3], gap="large")

with col_form:
    with st.container(border=True):
        if task_id == "blog":
            topic = st.text_input("Topic", value="Why local-first apps feel faster")
            audience = st.text_input("Audience", value="Product engineers and indie makers")
            tone = st.text_input("Tone", value="Clear, grounded, conversational")
            word_count = st.number_input("Word count", min_value=150, max_value=2000, value=600, step=50)
            keywords = st.text_input("Keywords (comma-separated)", value="latency, sync, offline")
            user_prompt = task.build_prompt(
                topic, audience, tone, int(word_count), keywords, structure_instruction(structure)
            )
        elif task_id == "email":
            purpose = st.text_input("Purpose", value="Follow up on a project proposal")
            recipient = st.text_input("Recipient", value="Engineering Manager")
            tone = st.selectbox("Tone", ["Formal", "Friendly", "Firm", "Concise"])
            key_points = st.text_area(
                "Key points",
                value="- Confirm receipt of the proposal\n- Offer a 15-minute call Thursday\n- Mention timeline flexibility",
                height=120,
            )
            user_prompt = task.build_prompt(
                purpose, recipient, tone, key_points, structure_instruction(structure)
            )
        elif task_id == "code_explain":
            language = st.selectbox("Language", ["Python", "JavaScript", "TypeScript", "SQL", "C++", "Java"])
            level = st.selectbox("Skill level", ["Beginner", "Intermediate", "Advanced", "Expert"])
            code = st.text_area(
                "Code snippet",
                value="def memoize(fn):\n    cache = {}\n    def wrapper(*args):\n        if args not in cache:\n            cache[args] = fn(*args)\n        return cache[args]\n    return wrapper",
                height=180,
            )
            user_prompt = task.build_prompt(code, language, level, structure_instruction(structure))
        else:
            platform = st.selectbox("Platform", ["LinkedIn", "X (Twitter)", "Instagram"])
            topic = st.text_input("Topic", value="Shipping a weekend AI tool without overengineering")
            tone = st.text_input("Tone", value="Honest, practical, concise")
            include_hashtags = st.checkbox("Include hashtags", value=True)
            include_emojis = st.checkbox("Include emojis", value=False)
            user_prompt = task.build_prompt(
                platform, topic, tone, include_hashtags, include_emojis, structure_instruction(structure)
            )

        output_format = st.segmented_control(
            "Output format",
            options=list(FORMATS.keys()),
            default="markdown",
            format_func=lambda k: FORMATS[k],
        ) or "markdown"

        generate_clicked = st.button("Generate draft", type="primary", use_container_width=True)

with col_out:
    with st.container(border=True):
        st.caption(f"`{model}`  |  Temp `{temperature:.2f}`")

        if generate_clicked:
            api_key = config.get_api_key(provider_id)
            if not api_key:
                st.error(
                    f"Missing API key for **{config.PROVIDERS[provider_id].label}**. "
                    f"Add it to your `.env` file (see `.env.example`)."
                )
            else:
                try:
                    provider = get_provider(provider_id, api_key)
                    placeholder = st.empty()
                    full_text = ""
                    for chunk in provider.stream_generate(
                        system_prompt=task.SYSTEM_PROMPT,
                        user_prompt=user_prompt,
                        model=model,
                        temperature=temperature,
                    ):
                        full_text += chunk
                        placeholder.markdown(full_text)
                    st.session_state["last_md"] = full_text
                except Exception as exc:
                    st.error(f"Generation failed: {exc}")

        last_md = st.session_state.get("last_md", "")
        if last_md:
            formatted = format_output(last_md, output_format)
            if not generate_clicked:
                if output_format == "markdown":
                    st.markdown(formatted)
                elif output_format == "html":
                    st.code(formatted, language="html")
                else:
                    st.text(formatted)

            word_total = len(formatted.split())
            st.caption(f"{word_total} words")
            st.download_button(
                label=f"Download (.{FILE_EXTENSIONS[output_format]})",
                data=formatted,
                file_name=f"quill_{task_id}.{FILE_EXTENSIONS[output_format]}",
                mime="text/plain",
            )
        elif not generate_clicked:
            st.markdown("### Nothing written yet.")
            st.caption(f"Fill in the {task.TITLE.lower()} fields, set temperature, then choose Generate draft.")