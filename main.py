from app.speech_engine import transcribe_audio
from app.validator import validate_transcript


if __name__ == "__main__":

    print("🎤 Enterprise Speech-to-Text Test")

    file_path = "data/test.m4a"

    transcript = transcribe_audio(file_path)

    if transcript is None:
        print("\n❌ Transcription Failed (Azure error)")
        exit()

    print("\nRaw Transcript:")
    print(transcript)

    if validate_transcript(transcript):
        print("\n✅ Transcript Passed Validation")
    else:
        print("\n❌ Transcript Failed Validation")
