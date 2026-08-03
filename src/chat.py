from textwrap import dedent

from openai import OpenAI

# Initialize client pointing to your local llama.cpp server
# Default llama.cpp server port is 8080. Update if your Jan CLI uses a different port.
client = OpenAI(base_url="http://127.0.0.1:6767/v1", api_key="no")

system = dedent("""You are a helpful, factual support assistant. 

Your task is to answer the user's question using ONLY the provided text under 'Context'. 
Greet the user accordingly.
""")


def stream_local_completion(
    query: str, context: list | str, model_name: str = "unsloth\\Qwen3-0_6B-IQ4_XS"
):
    """
    Streams a chat completion from a local llama.cpp instance.
    """
    try:
        response_stream = client.chat.completions.create(
            model=model_name,  # Often ignored by llama.cpp, but required by the SDK
            messages=[
                {"role": "system", "content": system},
                {
                    "role": "user",
                    "content": f"User query : {query} \n\n 'Context' : {context}",
                },
            ],
            stream=True,
        )

        for chunk in response_stream:
            # Safely grab the text token delta
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content

    except Exception as e:
        yield f"\n[Local Stream Error: {e}]"
