from initModel import llm

model = llm("groq:openai/gpt-oss-120b")

# history
history = []
while True:
    print("\n", "-" * 30, "\n")

    query = input("user: ")
    history.append({"role": "user", "content": query})

    if query.lower() in ["exit", "quit", "bye"]:
        break

    # # without streaming
    # response = model.invoke(history)
    # history.append({"role": "ai", "content": response.text})
    # print("ai:", response.text)

    # streaming
    response = model.stream(history)
    fullResponse = ""
    for chunk in response:
        fullResponse += chunk.text
        print(chunk.text, end="")
    history.append({"role": "ai", "content": fullResponse})
