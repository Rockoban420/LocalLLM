import argparse
import os

try:
    from .client import OllamaClient
except ImportError:
    from client import OllamaClient

DEFAULT_SYSTEM_PROMPT = """
You are a helpful AI assistant.
Keep answers concise, clear, and practical.
""".strip()


def build_client() -> OllamaClient:
    return OllamaClient(
        model=os.getenv("OLLAMA_MODEL", "my-llm-project"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    )


def get_chat_response(client: OllamaClient, prompt: str, system_prompt: str = DEFAULT_SYSTEM_PROMPT) -> str:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt},
    ]
    response = client.chat(messages)

    if isinstance(response, dict):
        if "message" in response and isinstance(response["message"], dict):
            return response["message"].get("content", "").strip()
        if "response" in response:
            return str(response["response"]).strip()

    raise ValueError(f"Unexpected response from Ollama: {response}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Chat with a local Ollama model.")
    parser.add_argument("prompt", nargs="?", help="Optional single prompt to send to the model.")
    args = parser.parse_args()

    client = build_client()

    try:
        client.ping()
    except Exception as exc:
        raise SystemExit(
            "Could not connect to Ollama. "
            "Start the Ollama service and make sure the model is available. "
            "Example: 'ollama pull llama3.2:3b' and 'ollama create my-llm-project -f Modelfile'. "
            f"Details: {exc}"
        ) from exc

    system_prompt = os.getenv("APP_SYSTEM_PROMPT", DEFAULT_SYSTEM_PROMPT)

    if args.prompt:
        print(get_chat_response(client, args.prompt, system_prompt))
        return

    print("Local Ollama chat started. Type 'exit' or 'quit' to end.")
    while True:
        user_prompt = input("You> ").strip()
        if user_prompt.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not user_prompt:
            continue
        print(f"Assistant> {get_chat_response(client, user_prompt, system_prompt)}")


if __name__ == "__main__":
    main()
