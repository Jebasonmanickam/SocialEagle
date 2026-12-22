from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

prompts = [
    "Explain Artificial Intelligence in simple terms with an example.",

    "What is Retrieval Augmented Generation (RAG)? Explain its working in simple steps.",

    """Explain how LangChain, LangSmith, vector databases,
    embeddings, and LLMs work together to build a complete
    RAG application. Include a practical real-world example."""
]

for i, prompt in enumerate(prompts, start=1):

    print("\n" + "=" * 60)
    print(f"RUN {i}")
    print("=" * 60)

    print(f"\nPrompt: {prompt}")

    try:
        response = llm.invoke(prompt)

        print(f"\nResponse:\n{response.content}")

    except Exception as e:
        print(f"\nError: {e}")
