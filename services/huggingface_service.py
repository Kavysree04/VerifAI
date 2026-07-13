import json
from openai import OpenAI
from config import HF_API_KEY

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=HF_API_KEY
)


async def analyze_text_with_mistral(prompt):
    try:

        response = client.chat.completions.create(
            model="Qwen/Qwen2.5-7B-Instruct:fastest",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional fact-checking assistant. Always respond ONLY with valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.1,
            max_tokens=400
        )

        generated_text = response.choices[0].message.content

        print("\nGenerated Text:\n")
        print(generated_text)

        start = generated_text.find("{")
        end = generated_text.rfind("}") + 1

        json_text = generated_text[start:end]

        analysis = json.loads(json_text)

        return analysis

    except Exception as e:

        print("\n===== HUGGING FACE ERROR =====")
        print(e)

        return {
            "assessment": "error",
            "reliability_score": 0,
            "reasoning": str(e)
        }