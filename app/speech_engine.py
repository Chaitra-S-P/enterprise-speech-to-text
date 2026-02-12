from openai import AzureOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Azure OpenAI Client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version=os.getenv("AZURE_OPENAI_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)


def transcribe_audio(file_path):

    attempts = 3

    for attempt in range(attempts):
        try:
            with open(file_path, "rb") as audio_file:

                response = client.audio.transcriptions.create(
                    file=audio_file,
                    model=os.getenv("AZURE_OPENAI_DEPLOYMENT")
                )

            return response.text

        except Exception as e:
            print(f"Attempt {attempt+1} failed:", e)

    return None
