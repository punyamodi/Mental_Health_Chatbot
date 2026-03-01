import gradio as gr

from chatbot.agent import ChatAgent
from chatbot.speech import SpeechProcessor
from chatbot.translator import LanguageTranslator
from config import config
from data.resources import HELPLINES, MOOD_OPTIONS, MOOD_QUESTIONS, MOOD_SCORE_MAP


def _build_resources_markdown() -> str:
    lines: list[str] = ["## Mental Health Helplines in India\n"]
    for name, info in HELPLINES.items():
        lines.append(f"### {name}")
        lines.append(f"**Phone:** {info['phone']}")
        if info.get("email"):
            lines.append(f"**Email:** {info['email']}")
        lines.append(f"**Hours:** {info['hours']}")
        lines.append(f"**Languages:** {info['languages']}")
        lines.append("")
    return "\n".join(lines)


def build_interface() -> gr.Blocks:
    agent = ChatAgent(api_key=config.openai_api_key, model=config.openai_model)
    speech = SpeechProcessor(model_name=config.whisper_model)
    translator = LanguageTranslator()
    resources_md = _build_resources_markdown()

    def send_text(
        message: str,
        eng_history: list,
        display_history: list,
    ) -> tuple[str, list, list]:
        if not message.strip():
            return "", eng_history, display_history
        translated, src_lang = translator.to_english(message)
        response = agent.respond(translated, eng_history)
        display_response = (
            translator.from_english(response, src_lang) if src_lang != "en" else response
        )
        new_eng = eng_history + [[translated, response]]
        new_disp = display_history + [[message, display_response]]
        return "", new_eng, new_disp

    def send_voice(
        audio: tuple | None,
        eng_history: list,
        disp_history: list,
    ) -> tuple[list, list, list, str | None]:
        if audio is None:
            return eng_history, disp_history, disp_history, None
        text = speech.transcribe(audio)
        translated, src_lang = translator.to_english(text)
        response = agent.respond(translated, eng_history)
        display_response = (
            translator.from_english(response, src_lang) if src_lang != "en" else response
        )
        audio_path = speech.synthesize(display_response, lang=src_lang)
        new_eng = eng_history + [[translated, response]]
        new_disp = disp_history + [[text, display_response]]
        return new_eng, new_disp, new_disp, audio_path

    def assess_mood(*answers: str) -> str:
        total = sum(MOOD_SCORE_MAP.get(a, 0) for a in answers)
        if total <= 4:
            severity = "minimal"
        elif total <= 9:
            severity = "mild"
        elif total <= 14:
            severity = "moderate"
        else:
            severity = "severe"
        prompt = (
            f"A user completed a 5-item mood check-in and scored {total} out of 15, "
            f"indicating {severity} distress. "
            "Provide a compassionate, non-diagnostic response that acknowledges their current state, "
            "offers practical coping suggestions, and recommends professional resources if appropriate."
        )
        return agent.respond(prompt, [])

    with gr.Blocks(title="Shruti — Mental Health Assistant", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# Shruti — Mental Health Assistant")
        gr.Markdown(
            "An empathetic AI companion for mental health support. "
            "Supports multiple languages and both text and voice interaction."
        )

        with gr.Tab("Chat"):
            text_eng_state = gr.State([])
            text_chatbot = gr.Chatbot(height=450, label="Conversation")
            with gr.Row():
                text_input = gr.Textbox(
                    placeholder="Type your message...",
                    label="Your message",
                    scale=9,
                    container=False,
                )
                text_send = gr.Button("Send", variant="primary", scale=1)
            text_clear = gr.Button("Clear conversation")

            send_text_inputs = [text_input, text_eng_state, text_chatbot]
            send_text_outputs = [text_input, text_eng_state, text_chatbot]

            text_send.click(fn=send_text, inputs=send_text_inputs, outputs=send_text_outputs)
            text_input.submit(fn=send_text, inputs=send_text_inputs, outputs=send_text_outputs)
            text_clear.click(
                fn=lambda: ("", [], []),
                outputs=[text_input, text_eng_state, text_chatbot],
            )

        with gr.Tab("Voice"):
            voice_eng_state = gr.State([])
            voice_disp_state = gr.State([])
            voice_chatbot = gr.Chatbot(height=350, label="Conversation")
            audio_input = gr.Audio(
                sources=["microphone"],
                type="numpy",
                label="Speak your message",
            )
            audio_output = gr.Audio(label="Shruti's response", autoplay=True)
            with gr.Row():
                voice_send = gr.Button("Send", variant="primary")
                voice_clear = gr.Button("Clear")

            voice_send.click(
                fn=send_voice,
                inputs=[audio_input, voice_eng_state, voice_disp_state],
                outputs=[voice_eng_state, voice_disp_state, voice_chatbot, audio_output],
            )
            voice_clear.click(
                fn=lambda: ([], [], [], None),
                outputs=[voice_eng_state, voice_disp_state, voice_chatbot, audio_output],
            )

        with gr.Tab("Mood Check"):
            gr.Markdown("### How have you been feeling?")
            gr.Markdown(
                "Answer the five questions below. "
                "Shruti will offer personalised support based on your responses."
            )
            mood_inputs = [
                gr.Radio(choices=MOOD_OPTIONS, label=q, value=MOOD_OPTIONS[0])
                for q in MOOD_QUESTIONS
            ]
            mood_btn = gr.Button("Get Support", variant="primary")
            mood_output = gr.Textbox(label="Shruti's response", lines=8)
            mood_btn.click(fn=assess_mood, inputs=mood_inputs, outputs=mood_output)

        with gr.Tab("Resources"):
            gr.Markdown(resources_md)

    return demo
