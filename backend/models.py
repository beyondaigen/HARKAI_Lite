from pydantic import BaseModel, Field
from typing import List, Optional

class Emotion(BaseModel):
    emotion: str

class LanguageAttribute(BaseModel):
    Language: str
    Locale: str
    Accent: str

class Utterance(BaseModel):
    speaker: str
    start_time: str
    end_time: str
    transcript: str
    non_speech_events: Optional[List[Emotion]] = None
    Language_Attributes: Optional[List[LanguageAttribute]] = None

class TranscriptionResult(BaseModel):
    audio_name: str
    utterances: List[Utterance]
    print("done")
