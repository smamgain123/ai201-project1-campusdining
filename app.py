import gradio as gr
from rag import ask


def handle_query(question):
    result = ask(question)

    sources = "\n".join(f"• {source}" for source in result["sources"])

    return result["answer"], sources


with gr.Blocks() as demo:
    gr.Markdown("# Rutgers Campus Dining Guide")

    question = gr.Textbox(
        label="Ask a question",
        placeholder="Which dining hall has the best breakfast?"
    )

    ask_button = gr.Button("Ask")

    answer = gr.Textbox(label="Answer", lines=8)

    sources = gr.Textbox(label="Sources", lines=5)

    ask_button.click(
        handle_query,
        inputs=question,
        outputs=[answer, sources]
    )

    question.submit(
        handle_query,
        inputs=question,
        outputs=[answer, sources]
    )

demo.launch()