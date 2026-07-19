from google import genai

# Replace with your actual API key
client = genai.Client(api_key="AIzaSyC5kzdheojZ2nRbEzgKL_bitHFTYYshBuw")

print("Available Models:\n")

for model in client.models.list():
    print(model.name)