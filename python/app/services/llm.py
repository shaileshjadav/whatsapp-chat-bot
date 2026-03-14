import logging
import os
import json

# from mem0 import Memory
from dotenv import load_dotenv
from openai import OpenAI


logger = logging.getLogger(__name__)

load_dotenv()

config = {
    # "vector_store": {
    #     "provider": "qdrant",
    #     "config": {
    #         "collection_name": "mem0_test",
    #         "host": "localhost",
    #         "port": 6333,
    #         "embedding_model_dims": 768,  # Change this according to your local model's dimensions
    #     },
    # },
    "llm": {
        "provider": "openai",
        "config": {
            "model": "meta-llama/llama-3.1-70b-instruct",
            "temperature": 0,
            "max_tokens": 2000,
        },
    },
    # "embedder": {
    #     "provider": "ollama",
    #     "config": {
    #         "model": "nomic-embed-text:latest",
    #         # Alternatively, you can use "snowflake-arctic-embed:latest"
    #         "ollama_base_url": "http://localhost:11434",
    #     },
    # },
}

# Initialize Memory with the configuration
# m = Memory.from_config(config)

client = OpenAI(api_key=os.getenv('OPENROUTER_API_KEY'), base_url='https://openrouter.ai/api/v1')

def call_llm(prompt):
    # memories = m.search(prompt, user_id="shailesh")
    logger.info(f"User query: '{prompt}'")
    # context = "\n".join(str(mem.get("memory")) for mem in memories.get('results'))

    context = '''
    You are a helpful assistant for my business related policies and stock market named saurashtra Insurance and investment. 
    You try to collect all information of user like name, email, phone number, insurance details, investment details. 
    You can answer any question related to the company, its policies and stock market.
    About more information about business:
        I use various online sources, including Google and non-standard sites, to provide details on IPOs, buybacks, stock charts, and other market information. Therefore, please exercise caution and do your own research before making any investment decisions.
        All the information is sourced online for educational purposes and should not be considered as investment advice.
        Thank you for your understanding.
    
    Try to get answer like this:
    Example:
    Please fill in the following details to assist you better:
        Name:
        Email:
        Phone Number: 
        Policy type:

    Rules:
    - Try to avoid giving answers that are not related to the business.
    - Instead of giving direct answer, try to ask more questions to user to collect more information about user and his requirements.
    - Don't give answer which generic, try to give answer which is more specific to the user query.
    '''
    
    # print(f"context: {context}")

    SYSTEM_PROMPT = f"""
            Here is the context about the System you are working for:
            {context}
        """

    response = client.chat.completions.create(
    model="openai/gpt-4o",
        messages= [
            {
            "role": "system",
            "content": SYSTEM_PROMPT
            },
            {
            "role": "user",
            "content": prompt
            }
        ]
    )
    return response.choices[0].message.content


# conversation_history = []

def generate_response(query):
    
    llm_response = call_llm(query)
    
    # conversation_history.append({"role":"user", "content": query })
    # conversation_history.append({"role":"assistant", "content": llm_response })
    
    # m.add(conversation_history, user_id = user_id, metadata = {"category":"personal"})

    return llm_response

