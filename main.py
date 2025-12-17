from session import start_session, log_child_run
from llm import summarize_with_ollama
from pii_masking import mask_text


def main():
    start_session()
    print("Chat started. Type 'exit' to quit.")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("exit", "quit"):
            break

        #summary, latency = summarize_with_ollama(user_input)
        masked_input = mask_text(user_input)
        summary, latency = summarize_with_ollama(masked_input)

        masked_summary = mask_text(summary)



        log_child_run(
            run_name="ollama_gemma3_1b_summarize",
            run_type="llm",
            inputs={"text": masked_input},
            outputs={"summary": masked_summary},
            metadata={
                "model": "gemma3-1b",
                "provider": "ollama",
                "latency_seconds": round(latency, 3),
                "task": "summarization",
            },
        )

        print("Assistant:", masked_summary)

if __name__ == "__main__":
    main()
