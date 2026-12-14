import tiktoken

text = "say my name ?"

tokenizer = tiktoken.encoding_for_model(model_name="gpt-4")
tokenId = tokenizer.encode(text)
print(tokenId)

tokens = tokenizer.decode(tokenId)
print(tokens)
