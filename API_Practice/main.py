from api_client import get_post,create_post,update_post,delete_post
from llm_client import build_chat_request, add_message, send_chat_request,history, request_data


# Testing api_client methods on main
'''
if __name__ == "__main__":
    print(get_post(1))
    print(create_post("My first post", "Learning Python APIs", 1))
    print(update_post(1,"Testing title", "body", 1))  
    print(delete_post(1))

# Calling fake LMM
history = []

add_message(history,"user","What is Python?")
add_message(history,"assistant","Python is a programming language")
final_message = build_chat_request("Can you show me an example?","example-model",history)

print(final_message)
'''
# Calling real LMM
history = []

while True:
    prompt = input("You: ")

    if prompt == "exit":
        break

    final_message_real = send_chat_request(prompt,history)
    if final_message_real is not None:
        add_message(history,"user",content=prompt)
        add_message(history,"assistant",content=final_message_real["message"]["content"])
        print(final_message_real["message"]["content"])
    else:
        print("Error connecting to the model")







