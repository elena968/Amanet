import sys
sys.stdout.reconfigure(encoding="utf-8")

from openai import OpenAI
import base64

client = OpenAI(
    base_url="https://litellm.vezilka.ai/v1",
    api_key="sk-d4C-HTc-t91RepfKZrnVzw",
)

path = r"D:\Produktivno\Vezilka 26\test.jpg"
image = base64.b64encode(open(path, "rb").read()).decode()
url = f"data:image/jpeg;base64,{image}"

reply = client.chat.completions.create(
    model="dots.mocr",
    temperature=0,
    max_tokens=2000,
    messages=[{
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": url}},
            {"type": "text", "text": "Extract the text content from this image."},
        ],
    }],
)

text = reply.choices[0].message.content

with open(r"D:\Produktivno\Vezilka 26\result.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("Saved to result.txt, characters:", len(text))