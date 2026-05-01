from services.llm_service import generate_summary


def summarize_text(text: str) -> str:
    trimmed_text = text.strip()[:12000]
    prompt = (
        "You are a helpful assistant. Summarize the following YouTube transcript.\n"
        "Return a clean response with:\n"
        "1) A 2-3 sentence overview\n"
        "2) 6-10 key bullet points\n"
        "3) A short 'Actionable takeaways' section\n\n"
        f"Transcript:\n{trimmed_text}"
    )
    return generate_summary(prompt)