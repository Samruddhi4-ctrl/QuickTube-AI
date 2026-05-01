import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


def generate_summary(prompt: str) -> str:
    payload = {"model": MODEL_NAME, "prompt": prompt, "stream": False}

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
    except requests.exceptions.ConnectionError as exc:
        raise RuntimeError(
            "Cannot connect to Ollama. Start it with: ollama run llama3.2:1b"
        ) from exc
    except requests.exceptions.Timeout as exc:
        raise RuntimeError("Ollama timed out while generating summary.") from exc
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Ollama request failed: {exc}") from exc

    data = response.json()
    output = data.get("response", "").strip()
    if not output:
        raise RuntimeError("Ollama returned an empty response.")

    return output