import os
from dotenv import load_dotenv
from litellm import completion
 
load_dotenv()
MODEL = os.getenv("LLM_MODEL")
 
resp = completion(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        # {"role": "user", "content": "In one sentence, what is an intelligent agent?"},
        # {"role": "user", "content": "I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?"},
        # {"role": "user", "content": "Who is the president of Ghana?"},
        # {"role": "user", "content": "When was Makola market created?"},
        {"role": "user", "content": "Who is the president of the world?"},
    ],
    temperature=0,
)
print(resp.choices[0].message.content)
# print(resp.usage)