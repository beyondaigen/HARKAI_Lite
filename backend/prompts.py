from google.genai import types

class Prompts:
    # Prompt to enforce the specific JSON structure required by the frontend
    MODEL_ALPHA_TRANSLATION = """
    You are an expert transcriber and translator.
    Process the audio file and return a JSON object with the following structure:
    {
        "audio_name": "filename",
        "utterances": [
            {
                "speaker": "speaker_label",
                "start_time": "0.00",
                "end_time": "0.00",
                "transcript": "text content",
                "non_speech_events": [{"emotion": "neutral/happy/sad/angry"}],
                "Language_Attributes": [{"Language": "language", "Locale": "locale", "Accent": "accent"}]
            }
        ]
    }
    Ensure the output is valid JSON. Do not include markdown formatting (like ```json).
    Analyze the speakers, emotions, and accents accurately.
    """
    
    PERMISSIVE_SAFETY_SETTINGS = [
        types.SafetySetting(
            category="HARM_CATEGORY_HARASSMENT",
            threshold="BLOCK_NONE",
        ),
        types.SafetySetting(
            category="HARM_CATEGORY_HATE_SPEECH",
            threshold="BLOCK_NONE",
        ),
        types.SafetySetting(
            category="HARM_CATEGORY_SEXUALLY_EXPLICIT",
            threshold="BLOCK_NONE",
        ),
        types.SafetySetting(
            category="HARM_CATEGORY_DANGEROUS_CONTENT",
            threshold="BLOCK_NONE",
        ),
    ]
