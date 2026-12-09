import os
from dotenv import load_dotenv
from litellm import completion
from tools import wiki_lookup, calculator
import re


load_dotenv()
MODEL = os.getenv("LLM_MODEL")
 
def build_prompt():
    system_prompt = """You are a helpful assistant. MAKE NO TOOL CALLS. Don't do the actual calculations, calls or parsing. For every query made by the user, you provide output matching this format below:
                    Thought: <your reasoning>
                    Action: calculator | wiki_lookup | finish 
                    Action Input: <input for the tool, or the final answer if finish>
                    I take care of computing or executing any tool calls and not you. Only define the action; for instance, calculate when a user asks some arithmetic or wiki lookup when a user asks a question requesting info.
                    """
    return system_prompt

def main():
    running = True 
    query = "User: "
    # bot = "Bot: "
    
    messages = [{"role": "system", "content": build_prompt()}]
    
    if not MODEL:
        print("Model not specified")
        return
        
    while running:
        prompt = input(query)
        
        if prompt == "quit":
            print("Program quitting...")
            running = False
            break
        
        if prompt == " " or prompt== "":
            continue 
        
        messages.append({"role":"user", "content":prompt})
        response = ask(messages)
        print(f"\n(Bot) \n{response}\n")
        messages.append({"role":"assistant", "content":response})
    
def ask(messages: str):
    resp = completion(
        model=MODEL,
        messages=messages,
        temperature=0,
        stop=["Observation:"],
    )
    return resp.choices[0].message.content
    # print(resp.usage)


ACTION_RE = re.compile(r"Action:\s*(\w+)\s*\nAction Input:\s*(.*)", re.DOTALL)
 
def parse(text):
    m = ACTION_RE.search(text)
    if not m:
        return None, None
    return m.group(1).strip(), m.group(2).strip()


if __name__== "__main__":
    main()