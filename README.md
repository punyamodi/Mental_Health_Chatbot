# Shruti — Mental Health Chatbot

An empathetic, multilingual AI chatbot providing mental health support, crisis resources, and mood assessment through text and voice interactions. Built with OpenAI GPT-3.5, Whisper speech recognition, and a Gradio web interface.

<img width="1280" alt="Shruti chat interface" src="https://github.com/punyamodi/Mental_Health_Chatbot/assets/68418104/84a1faea-a034-47a7-bc83-f103a07f49b9">

## Features

- **Multilingual** — Automatically detects the input language and responds in kind using Google Translate
- **Text Chat** — Conversational support powered by GPT-3.5-turbo with persistent session history
- **Voice Conversation** — Speak and receive spoken responses via OpenAI Whisper (ASR) and gTTS (TTS)
- **Mood Check-In** — PHQ-inspired five-question assessment with personalised AI feedback
- **Crisis Resources** — Curated database of psychiatric helplines across India with immediate escalation for at-risk users

<img width="1280" alt="Shruti voice interface" src="https://github.com/punyamodi/Mental_Health_Chatbot/assets/68418104/14f0fc39-d01e-45f6-8b28-7fcfd95fb867">

## Architecture

```mermaid
graph LR
    A[User] -->|text| B[Language Detection]
    A -->|audio| C[Whisper ASR]
    C -->|transcript| B
    B -->|English text| D[GPT-3.5-turbo]
    D -->|English response| E{Translate back?}
    E -->|non-English| F[Google Translate]
    E -->|English| G[Text Output]
    F --> G
    G -->|text tab| H[Chatbot UI]
    G -->|voice tab| I[gTTS synthesis]
    I --> H
```

## Project Structure

```
Mental_Health_Chatbot/
├── app.py               # Entry point
├── config.py            # Environment-based configuration
├── requirements.txt
├── .env.example
├── chatbot/
│   ├── agent.py         # OpenAI ChatAgent
│   ├── speech.py        # Whisper ASR and gTTS TTS
│   └── translator.py    # Multilingual support
├── data/
│   └── resources.py     # System prompt, helplines, mood questions
└── ui/
    └── interface.py     # Gradio interface builder
```

## Installation

```bash
git clone https://github.com/punyamodi/Mental_Health_Chatbot.git
cd Mental_Health_Chatbot
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and set your OpenAI API key:

```
OPENAI_API_KEY=your_key_here
```

## Usage

```bash
python app.py
```

Open [http://localhost:7860](http://localhost:7860) in your browser.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `OPENAI_API_KEY` | — | **Required.** Your OpenAI API key |
| `OPENAI_MODEL` | `gpt-3.5-turbo` | OpenAI model to use |
| `WHISPER_MODEL` | `openai/whisper-base.en` | Whisper model for speech recognition |
| `GRADIO_HOST` | `0.0.0.0` | Host to bind the Gradio server |
| `GRADIO_PORT` | `7860` | Port for the Gradio server |
| `GRADIO_SHARE` | `false` | Set `true` to generate a public Gradio link |

## Mental Health Helplines

| Organisation | Phone | Hours |
|---|---|---|
| iCALL (TISS Mumbai) | +91-9152987821 | Mon-Sat, 8am-10pm |
| Vandrevala Foundation | +91-9999666555 | 24/7 |
| NIMHANS Bangalore | 080-46110007 | Toll-free |
| MPower | 1800120820050 | 24/7 toll-free |
| Manntalks | +918686139139 | Mon-Sun, 9am-6pm |
| Samaritans Mumbai | +91-8422984528 | Daily |
| Arpita Foundation Bangalore | 080-23655557 | Mon-Sun, 7am-9pm |

## Requirements

- Python 3.9+
- OpenAI API key

## Contributing

Contributions are welcome. Please open an issue to discuss the change before submitting a pull request.

## Disclaimer

Shruti is not a substitute for professional mental health care. If you or someone you know is in crisis, please contact a helpline immediately.

---

*Originally developed at a Hackathon hosted at IIIT Nagpur, organised by Crisper.*
