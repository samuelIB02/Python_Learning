# Building LLM request + Adding a history 

def build_chat_request(prompt, model="example-model",history=None):
    if history is None:
        history=[]

    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        }
    ] 
    messages = messages + history

    new_message = [{
        "role":"user",
        "content":prompt
    }]

    messages = messages + new_message

    
    request_data =  {
        "model": model,
        "messages": messages
    }     
    return request_data

history = [
    {"role": "user", "content": "What is Python?"},
    {"role": "assistant", "content": "Python is a programming language."}
]

request_data = build_chat_request(
    "Can you show me an example?",
    history=history
)

print(request_data)

