import tempfile

import numpy as np
from gtts import gTTS
from transformers import pipeline


class SpeechProcessor:
    def __init__(self, model_name: str) -> None:
        self._model_name = model_name
        self._transcriber = None

    @property
    def transcriber(self):
        if self._transcriber is None:
            self._transcriber = pipeline(
                "automatic-speech-recognition",
                model=self._model_name,
            )
        return self._transcriber

    def transcribe(self, audio: tuple) -> str:
        sampling_rate, audio_data = audio
        audio_array = audio_data.astype(np.float32)
        peak = np.max(np.abs(audio_array))
        if peak > 0:
            audio_array = audio_array / peak
        result = self.transcriber({"sampling_rate": sampling_rate, "raw": audio_array})
        return result["text"].strip()

    def synthesize(self, text: str, lang: str = "en") -> str | None:
        tmp_path = tempfile.mktemp(suffix=".mp3")
        for attempt_lang in (lang, "en"):
            try:
                tts = gTTS(text=text, lang=attempt_lang)
                tts.save(tmp_path)
                return tmp_path
            except Exception:
                continue
        return None
