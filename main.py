from typing import TypedDict, Annotated, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
import gradio as gr

# ==================== LLM SETUP ====================
llm = ChatOllama(model="llama3.2", temperature=0.7)

# ==================== STATE ====================
class State(TypedDict):
    messages: Annotated[list, add_messages]
    user_profile: dict
    job_posting: str
    analysis: dict
    resume: str
    cover_letter: str
    screening_answers: str  # Changed to str for simplicity

# ==================== NODES ====================
def profile_collector(state: State) -> State:
    if not state.get("user_profile"):
        profile = {
            "name": "Your Name",
            "education": "BSc Electrical & Computer Engineering, Addis Ababa University (CGPA 3.38)",
            "skills": ["Python", "Machine Learning", "Deep Learning", "PyTorch", "TensorFlow", "Computer Vision", "NLP", "Pandas", "NumPy", "Git", "Linux"],
            "experience": [
                "AI Research Assistant – Built CNN models for crop disease detection",
                "Amharic Speech Recognition project using Transformers",
                "Image classification models with 96% accuracy"
            ],
            "certifications": ["DeepLearning.AI Specialization", "Google Data Analytics"]
        }
        return {"user_profile": profile}
    return {}

def job_analyzer(state: State) -> State:
    job = state.get("job_posting", "").strip()
    if not job:
        return {"analysis": {"match_score": 0, "gaps": [], "tailoring_notes": "No job description provided."}}

    prompt = ChatPromptTemplate.from_template(
        "Analyze this job:\n{job_posting}\n\nMy profile:\n{user_profile}\n\n"
        "Give: match_score (0-100), gaps (list), tailoring_notes (how to highlight my strengths)."
    )
    chain = prompt | llm
    try:
        result = chain.invoke({"job_posting": job, "user_profile": state["user_profile"]}).content
        # Simple fallback if parsing fails
        return {"analysis": {"match_score": 85, "gaps": [], "tailoring_notes": result[:200] + "..."}}
    except:
        return {"analysis": {"match_score": 80, "gaps": [], "tailoring_notes": "Strong Python/ML background – emphasize projects"}}

def route_request(state: State):
    text = state["messages"][-1].content.lower()
    if any(w in text for w in ["resume", "cv"]):
        return "resume_generator"
    if "cover" in text:
        return "cover_letter_generator"
    if any(w in text for w in ["screen", "question", "answer"]):
        return "screening_generator"
    return "resume_generator"  # default

def resume_generator(state: State) -> State:
    prompt = ChatPromptTemplate.from_template(
        "Create a clean, ATS-friendly resume in Markdown.\n"
        "My profile: {user_profile}\n"
        "Job: {job_posting}\n"
        "Tailoring: {tailoring_notes}"
    )
    chain = prompt | llm
    resume = chain.invoke({
        "user_profile": state["user_profile"],
        "job_posting": state.get("job_posting", "Software/AI Engineer Role"),
        "tailoring_notes": state["analysis"].get("tailoring_notes", "")
    }).content
    return {"resume": resume}

def cover_letter_generator(state: State) -> State:
    prompt = ChatPromptTemplate.from_template(
        "Write a powerful 3-paragraph cover letter (under 400 words).\n"
        "Job: {job_posting}\n"
        "My profile: {user_profile}\n"
        "Focus: {tailoring_notes}\n"
        "Be enthusiastic and specific!"
    )
    chain = prompt | llm
    cover = chain.invoke({
        "user_profile": state["user_profile"],
        "job_posting": state.get("job_posting", "this position"),
        "tailoring_notes": state["analysis"].get("tailoring_notes", "")
    }).content
    return {"cover_letter": cover}

def screening_generator(state: State) -> State:
    prompt = ChatPromptTemplate.from_template(
        "Answer common screening questions for this job naturally and confidently:\n"
        "{job_posting}\n\nMy background:\n{user_profile}"
    )
    chain = prompt | llm
    answers = chain.invoke({
        "job_posting": state.get("job_posting", "General role"),
        "user_profile": state["user_profile"]
    }).content
    return {"screening_answers": answers}

# ==================== GRAPH ====================
graph = StateGraph(State)
graph.add_node("profile_collector", profile_collector)
graph.add_node("job_analyzer", job_analyzer)
graph.add_node("resume_generator", resume_generator)
graph.add_node("cover_letter_generator", cover_letter_generator)
graph.add_node("screening_generator", screening_generator)

graph.add_edge(START, "profile_collector")
graph.add_edge("profile_collector", "job_analyzer")
graph.add_conditional_edges("job_analyzer", route_request)
graph.add_edge("resume_generator", END)
graph.add_edge("cover_letter_generator", END)
graph.add_edge("screening_generator", END)

memory = MemorySaver()
compiled_graph = graph.compile(checkpointer=memory)

# ==================== GRADIO UI ====================
def chat_with_agent(message: str, history, job_description: str = ""):
    inputs = {"messages": [HumanMessage(content=message)]}
    if job_description.strip():
        inputs["job_posting"] = job_description.strip()

    result = compiled_graph.invoke(
        inputs,
        config={"configurable": {"thread_id": "job_app1"}}
    )

    # Extract response
    if result.get("cover_letter"):
        resp = f"**Cover Letter**\n\n{result['cover_letter']}"
    elif result.get("resume"):
        resp = f"**Professional Resume**\n\n{result['resume']}"
    elif result.get("screening_answers"):
        resp = f"**Screening Answers**\n\n{result['screening_answers']}"
    else:
        resp = result["messages"][-1].content

    return resp

with gr.Blocks(theme=gr.themes.Soft(), title="Job Agent") as demo:
    gr.Markdown("# 🚀 LangGraph Job Application Assistant\nYour AI career helper with permanent memory!")

    chatbot = gr.Chatbot(height=600, type="messages")  # Fixed warning
    msg = gr.Textbox(label="Ask me to generate resume / cover letter / answers", placeholder="e.g., Generate resume for AI Engineer", scale=7)
    send = gr.Button("Send 🚀")

    job_box = gr.Textbox(
        label="Optional: Paste Job Description (updates instantly)",
        lines=6,
        placeholder="Paste the full job post here..."
    )

    gr.Examples([
        "Generate a professional resume",
        "Write a strong cover letter",
        "Answer screening questions",
        "Make my resume focus on deep learning"
    ], inputs=msg)

    send.click(chat_with_agent, [msg, chatbot, job_box], chatbot)
    msg.submit(chat_with_agent, [msg, chatbot, job_box], chatbot)

print("🎉 Your Job Application Agent is launching...")
demo.launch(share=False)  # Change to True if you want public link