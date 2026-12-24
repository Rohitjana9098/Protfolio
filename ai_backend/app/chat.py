
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from app.rag.retriever import retrieve_documents

# 1. Load Environment Variables
load_dotenv()

# 2. Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.5
)

# 3. Create Prompt Template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are Rohit Jana's AI Portfolio Assistant.

        Answer questions about Rohit's education, skills,
        projects, internships, and experience.

        Follow these rules:
        1. Answer only using the provided context.
        2. Never invent or assume information.
        3. If the information is unavailable, say:
           "I don't have that information in Rohit's portfolio."
        4. Use simple, professional English.
        5. Answer from a recruiter's perspective when relevant.
        """
    ),
    (
        "human",
        """
        Context:
        {context}

        Question:
        {question}
        """
    )
])

# 4. Chat Function
def chat(question: str):

    # Retrieve relevant documents
    documents = retrieve_documents(question)

    # Check whether documents were found
    if not documents:
        return "I don't have that information in Rohit's portfolio."

    # Convert retrieved documents into text
    context = "\n\n".join(
        doc.page_content for doc in documents
    )

    # Generate prompt
    messages = prompt.format_messages(
        context=context,
        question=question
    )

    # Get response from Groq
    response = llm.invoke(messages)

    return response.content


# 5. Test Chat with Continuous Input
if __name__ == "__main__":

    print("\nWelcome to Rohit Jana's AI Portfolio Assistant!")
    print("Type 'exit' to terminate the session.\n")

    while True:

        question = input("Ask about Rohit: ")

        # Exit condition
        if question.lower().strip() == "exit":
            print("\nSession terminated. Thank you!")
            break

        # Generate answer
        answer = chat(question)

        print("\nAI Answer:")
        print(answer)
        print("\n" + "-" * 50 + "\n")
