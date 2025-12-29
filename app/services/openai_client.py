from openai import OpenAI

client = OpenAI()

def llm_generate(prompt: str) -> str:
    resp = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )
    return resp.output_text