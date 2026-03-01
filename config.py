import os
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    openai_api_key: str = field(default_factory=lambda: os.getenv("OPENAI_API_KEY", ""))
    openai_model: str = field(default_factory=lambda: os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"))
    whisper_model: str = field(default_factory=lambda: os.getenv("WHISPER_MODEL", "openai/whisper-base.en"))
    gradio_host: str = field(default_factory=lambda: os.getenv("GRADIO_HOST", "0.0.0.0"))
    gradio_port: int = field(default_factory=lambda: int(os.getenv("GRADIO_PORT", "7860")))
    gradio_share: bool = field(default_factory=lambda: os.getenv("GRADIO_SHARE", "false").lower() == "true")


config = Config()
