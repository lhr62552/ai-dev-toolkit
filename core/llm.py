import json
import os


def call_llm(prompt: str) -> dict:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {}
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": "你是资深研发负责人，只输出 JSON。"},
                      {"role": "user", "content": prompt}],
            temperature=0.3)
        return json.loads(resp.choices[0].message.content)
    except Exception as exc:
        print("LLM call failed, fallback to mock:", exc)
        return {}
