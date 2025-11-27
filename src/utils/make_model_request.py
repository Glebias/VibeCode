from openai import OpenAI
import os
from dotenv import load_dotenv
from src.utils.model_names import CODE_MODEL, UNIV_MODEL, EMB_MODEL

load_dotenv()
client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))

def make_request(
        model_name: str,
        main_mes: str,
        system_mes: str = "Ты ассистент, отвечай на вопросы.",
        output_strategy: str = "non‑stream"
    ) -> str:

    if model_name == CODE_MODEL or model_name == UNIV_MODEL:

        if output_strategy == "non‑stream":

            resp = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": f"/no_think {system_mes}"},
                    {"role": "user", "content": main_mes},
                ],
                temperature=0.7,
                top_p=0.9,
                max_tokens=256,
            )

            return resp.choices[0].message.content[19:] # :19 Пропускаем ненужную ифнормацию

        elif output_strategy == "stream":

            with client.chat.completions.stream(
                model=model_name,
                messages=[{"role": "user", "content": f"/no_think {main_mes}"}],
                max_tokens=400,
            ) as stream:
                for event in stream:
                    if event.type == "chunk":
                        delta = getattr(event.chunk.choices[0].delta, "content", None)
                        if delta:
                            print(delta, end="", flush=True)
                    elif event.type == "message.completed":
                        print()  

        else:
            if output_strategy == None:
                raise ValueError("Enter strategy pls")
            else:
                raise ValueError("Such strategy doesn't exist")
    
    elif model_name == EMB_MODEL:

        emb = client.embeddings.create(
            model=model_name,
            input=[
                main_mes
            ],
        )

        return emb.data[0].embedding
    
    else:
        raise ValueError("No such model name")

