import ollama


def ask_llm(prompt):

    print("\n[LLM] Prompt:")
    print(prompt)

    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}]
    )

    result = response["message"]["content"]

    print("\n[LLM] Response:")
    print(result)

    return result