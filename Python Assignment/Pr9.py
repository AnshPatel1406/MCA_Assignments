import base64

text = "Hello$World"
encoded = base64.b64encode(text.encode()).decode()

print("Original:", text)
print("Base64:", encoded)
