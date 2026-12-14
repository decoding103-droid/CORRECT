import gradio as gr
from grammar import correct_grammar
from pathlib import Path

CSS = Path(__file__).with_name(
    "correct_notebook.css"
).read_text(encoding="utf-8")



def teacher_card(face, message):
    return f"""
    <div id="teacher">
        <div id="teacher-face">{face}</div>
        <p id="teacher-name">Your little teacher</p>
        <p>{message}</p>
    </div>
    """


def correct_and_update_teacher(text):
    if not text or not text.strip():
        return (
            "Please enter some text.",
            teacher_card("🙂", "I'm waiting for your sentence!")
        )

    result = correct_grammar(text)

    if result.strip() == text.strip():
        return (
            result,
            teacher_card("🤔", "Have a look! I couldn't find a change.")
        )

    return (
        result,
        teacher_card("🤩", "Yay! I've checked your writing!")
    )


def clear_everything():
    return (
        "",
        "",
        teacher_card("🙂", "Ready for your next sentence!")
    )


with gr.Blocks(
    theme=gr.themes.Soft(),
    css=CSS,
    title="CORRECT | Your Grammar Notebook"
) as demo:

    gr.HTML("""
    <div id="brand">
        <h1>✦ CORRECT</h1>
        <p>YOUR PERSONAL GRAMMAR NOTEBOOK</p>
    </div>
    """)

    with gr.Row(elem_id="notebook", equal_height=True):

        with gr.Column(scale=1, elem_id="left-page"):

            gr.HTML("""
            <div class="date-label">A LITTLE SPACE TO LEARN</div>
            <div class="page-heading">Today's Inspiration</div>

            <div id="memory-photo">🌼</div>

            <div class="quote">
                "Every word you learn<br>
                brings you closer to expressing yourself."
            </div>

            <div class="streak">
                ✧ YOUR DAILY WRITING JOURNEY ✧
                <br><br>
                One sentence at a time.
            </div>
            """)

        with gr.Column(scale=1, elem_id="right-page"):

            gr.HTML("""
            <div class="date-label">YOUR WRITING CORNER</div>
            <div class="page-heading">Dear Notebook...</div>
            """)

            input_text = gr.Textbox(
                label="Write your sentence here",
                placeholder="Start writing your thoughts...",
                lines=3,
                elem_id="original"
            )

            correct_button = gr.Button(
                "✎  Correct my grammar",
                elem_id="correct-button"
            )

            output_text = gr.Textbox(
                label="Teacher's red-pen correction",
                placeholder="Your corrected sentence will appear here...",
                lines=3,
                interactive=False,
                elem_id="corrected"
            )

            clear_button = gr.Button(
                "Clear notebook",
                elem_id="clear-button"
            )

    teacher = gr.HTML(
        teacher_card("🙂", "I'm here to help you write!"),
        elem_id="teacher-widget"
    )

    correct_button.click(
        fn=correct_and_update_teacher,
        inputs=input_text,
        outputs=[output_text, teacher]
    )

    clear_button.click(
        fn=clear_everything,
        inputs=[],
        outputs=[input_text, output_text, teacher]
    )


if __name__ == "__main__":
    demo.launch()
