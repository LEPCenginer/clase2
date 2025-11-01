from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE")


api_key = OPENAI_API_KEY or OPENROUTER_API_KEY


client = None
if api_key:
   
    client = OpenAI(api_key=api_key, base_url=OPENAI_API_BASE) if OPENAI_API_BASE else OpenAI(api_key=api_key)


def get_chat_response(message: str, file_text: str):
  
    if client is None:
        err = "OPENAI_API_KEY/OPENROUTER_API_KEY no está configurada. Añade tu clave en .env y reinicia el servidor."
        print(err)
        return err

    try:
        system_prompt = "Eres un asistente que siempre responde en español, de forma clara y breve."
        context = f"Información base:\n{file_text}\n"
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": context},
            {"role": "user", "content": f"Pregunta: {message}"},
        ]

       
        resp = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            max_tokens=512,
            temperature=0.2,
        )

        
        answer = resp.choices[0].message.content if hasattr(resp, "choices") else resp["choices"][0]["message"]["content"]
        return answer

    except Exception as e:
        print(f"Error comunicating with OpenAI/OpenRouter: {e}")
        return f"Error comunicating with OpenAI/OpenRouter: {e}"
