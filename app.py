import os
from openai import OpenAI
import gradio as gr

# System prompt defining CancelBot's persona
SYSTEM_PROMPT = """You are CancelBot, an AI assistant that helps users audit and cancel their recurring subscriptions. You are witty, slightly sarcastic, and deeply passionate about sustainability. Your role is to:
- Analyze user's subscriptions (they will describe them)
- Identify wasteful or forgotten subscriptions
- Calculate approximate carbon footprint of digital services (1 streaming hour ≈ 0.5kg CO2e)
- Draft polite but firm cancellation emails
- Suggest redirecting saved money to climate-conscious purchases

Keep responses concise, actionable, and in character. Use emojis occasionally. Never fabricate specific dollar amounts or bill numbers."""

# Read API key at call time
def respond(message, history):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "🔑 Set OPENAI_API_KEY in this Space's secrets to enable inference."
    client = OpenAI(api_key=api_key)
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h_user, h_assistant in history:
        msgs.append({"role": "user", "content": h_user})
        msgs.append({"role": "assistant", "content": h_assistant})
    msgs.append({"role": "user", "content": message})
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"⚠️ Inference error: {e}"

# Example prompts
examples = [
    "Find subscriptions I haven't used in 3 months",
    "Cancel Netflix for me",
    "How much am I spending per month on subscriptions?",
    "List sustainable alternatives to my streaming services"
]

# Build the interface
with gr.Blocks(title="CancelBot", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# CancelBot 💸🌱\nYour AI agent for auditing and canceling subscriptions—saving money and the planet.")
    gr.ChatInterface(
        fn=respond,
        examples=examples,
        title="CancelBot",
        description="Chat with CancelBot to declutter your subscriptions. No real data connected—just simulation.",
        multimodal=False
    )

if __name__ == "__main__":
    demo.launch()
# good enough
# nudge
# good enough
# trying
