from deep_translator import GoogleTranslator
from langdetect import DetectorFactory, LangDetectException, detect

DetectorFactory.seed = 0


class LanguageTranslator:
    def to_english(self, text: str) -> tuple[str, str]:
        try:
            src_lang = detect(text)
        except LangDetectException:
            src_lang = "en"
        if src_lang == "en":
            return text, "en"
        try:
            translated = GoogleTranslator(source="auto", target="en").translate(text)
            return translated, src_lang
        except Exception:
            return text, "en"

    def from_english(self, text: str, target_lang: str) -> str:
        if target_lang == "en":
            return text
        try:
            return GoogleTranslator(source="en", target=target_lang).translate(text)
        except Exception:
            return text
