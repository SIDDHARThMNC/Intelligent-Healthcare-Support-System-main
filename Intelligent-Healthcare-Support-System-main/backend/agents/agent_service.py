from backend.rag.rag_service import search_documents
from backend.services.azure_openai import ask_openai
from backend.agents.mcp import ConversationManager


def run_agents(user_input: str):
    context = search_documents(user_input, top_n=2)
    document_summary = "\n\n".join([f"{item['document']}: {item['content']}" for item in context])

    conversation = ConversationManager()
    conversation.add_message("assistant", "You are a healthcare support agent.")
    conversation.add_message("user", f"Patient symptoms: {user_input}")
    if document_summary:
        conversation.add_message("system", f"Reference documents:\n{document_summary}")

    triage_prompt = (
        "You are the Triage Agent. Review the patient symptoms and recommend whether the case should be escalated to a clinician, "
        "suggest a likely medical condition, and provide guiding next steps.\n\n"
        f"Conversation history:\n{conversation.format_conversation()}"
    )
    triage_response = ask_openai(triage_prompt, max_tokens=250)
    conversation.add_message("assistant", triage_response)

    knowledge_prompt = (
        "You are the Medical Knowledge Agent. Based on the patient scenario and the reference documents, "
        "provide a short, compassionate explanation of possible conditions, monitoring advice, and privacy considerations.\n\n"
        f"Conversation history:\n{conversation.format_conversation()}"
    )
    knowledge_response = ask_openai(knowledge_prompt, max_tokens=250)
    conversation.add_message("assistant", knowledge_response)

    return {
        "triage": triage_response,
        "medical_advice": knowledge_response,
        "sources": [item["document"] for item in context],
        "history": conversation.get_history(),
    }
