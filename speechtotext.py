import sys
sys.stdout.reconfigure(encoding="utf-8")

from openai import OpenAI

client = OpenAI(
    base_url="https://litellm.vezilka.ai/v1",
    api_key="sk-d4C-HTc-t91RepfKZrnVzw",
)

path = r"D:\Produktivno\Vezilka 26\trpejca.mp3"   # change to your audio file's real name

with open(path, "rb") as audio:
    result = client.audio.transcriptions.create(
        model="whisper",
        file=audio,
        language="mk",   
    )

text = result.text

with open(r"D:\Produktivno\Vezilka 26\transcript.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("Saved to transcript.txt, characters:", len(text))