import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SAVE_FILE = "saved_blog.txt"

def save_blog(updated_text):
    """Save updated blog for downstream modules."""
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        f.write(updated_text)


def translate_blog(text, lang_code):
    prompt = f"""
    Translate the following blog into language code '{lang_code}'.
    Maintain tone, readability, and formatting.

    TEXT:
    {text}
    """

    resp = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    translated = resp.choices[0].message.content
    save_blog(translated)
    return translated


def rewrite_blog(text, style):
    prompt = f"""
    Rewrite the blog using this tone/style: {style}.
    Do NOT change meaning. Improve flow and readability.

    TEXT:
    {text}
    """

    resp = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    rewritten = resp.choices[0].message.content
    save_blog(rewritten)
    return rewritten


def adjust_length(text, mode):
    mode_prompt = "shorten this blog without losing meaning" if mode == "Shorten" else "expand this blog with more depth"

    prompt = f"""
    Please {mode_prompt}. Maintain tone and structure.

    TEXT:
    {text}
    """

    resp = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    updated = resp.choices[0].message.content
    save_blog(updated)
    return updated
