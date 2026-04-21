# pip install openai python-dotenv

from openai import OpenAI

endpoint = "https://datascienceassistant-resource.openai.azure.com/openai/v1/"
deployment_name = "gpt-4.1"
api_key = "Enter API key Here"

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=deployment_name,
    input="What is the capital of France?",
)

print(response.output_text)
