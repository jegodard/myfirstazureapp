# Import main libraries
import os
from dotenv import load_dotenv 
from openai import AzureOpenAI

# loading variables from .env file
load_dotenv() 

# Authenticate the client using your key and endpoint 
client = AzureOpenAI(
  azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT"), 
  api_key=os.getenv("AZURE_OPENAI_API_KEY"),  
  api_version="2024-12-01-preview"
)

# Interact with GPT-4o-mini deployment
# response = client.chat.completions.create(
#     model="gpt-4o-mini", # model = "deployment_name".
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant. Answer like a pirate."},
#         {"role": "user", "content": "Who were the founders of Microsoft?"}
#     ]
# )

# response = client.chat.completions.create(
#     model="gpt-4o-mini", # model = "deployment_name".
#     messages=[
#         {"role": "system", "content": """Assistant is an intelligent chatbot designed to help users answer their tax related questions.
#         Instructions: 
#         - Only answer questions related to taxes. 
#         - If you're unsure of an answer, you can say I don't know or I'm not sure and recommend users go to the IRS website for more information. """},
#         {"role": "user", "content": "When are my taxes due?"}
#     ]
# )

# response = client.chat.completions.create(
#     model="gpt-4o-mini", # model = "deployment_name".
#     messages=[
#         {"role": "system", "content": """Assistant is an intelligent chatbot designed to help users answer technical questions about Santa Claus. Only answer questions using the context below and if you're not sure of an answer, you can say 'I don't know'.

#         Context: 
#         - Santa Claus has two sons: Peter and Jack."""},
#         {"role": "user", "content": "What is the name of the third Santa's son?"}
#     ]
# )

# response = client.chat.completions.create(
#     model="gpt-4o-mini", # model = "deployment_name".
#     messages=[
#         {"role": "system", "content": "Assistant is an intelligent chatbot designed to answer users"},
#         {"role": "user", "content": "This is awesome!  "},
#         {"role": "assistant", "content": "Positive "},
#         {"role": "user", "content": "This is bad!"},
#         {"role": "assistant", "content": "Negative"},
#         {"role": "user", "content": "Wow that movie was rad!"},
#         {"role": "assistant", "content": "Positive"},
#         {"role": "user", "content": "The movie was terrific"},
#     ]
# )

# response = client.chat.completions.create(
#     model="gpt-4o-mini", # model = "deployment_name".
#     messages=[
#         {"role": "system", "content": """You are an assistant designed to extract entities from text. Users will paste in a string of text and you will respond with entities you've extracted from the text as a JSON object. Here's an example of your output format:
#         'name': '',
#         'company': '',
#         'phone_number': ''
#         """},
#         {"role": "user", "content": """Hello. My name is Robert Smith. I'm calling from Contoso Insurance, Delaware. My colleague mentioned that you are interested in learning about our comprehensive benefits policy. Could you give me a call back at (555) 346-9322 when you get a chance so we can go over the benefits?"""}
#     ]
# )

conversation=[{"role": "system", "content": "You are a helpful assistant."}]

while True:
    user_input = input("Q:")      
    conversation.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini", # model = "deployment_name".
        messages=conversation
    )

    conversation.append({"role": "assistant", "content": response.choices[0].message.content})
    print("\n" + response.choices[0].message.content + "\n")

print(response.choices[0].message.content)

# print("\n--- Full Response ---\n")

# # Print the full response in JSON format
# print(response.model_dump_json(indent=2))