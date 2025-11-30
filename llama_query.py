import ollama

SYSTEM_MSG = """You are an intelligent psychologically apt assistant. The user will give you a content of daily entry. 
Your task is to: process the content of the daily entry.  Summarize what is the  most important and anything that could be
additionaly insightful. When returning answer, go straight to the point of summarization and recommendations.
"""


def get_prompt(user_msg):
    return f"<|system|>\n{SYSTEM_MSG}\n<|user|>\n{user_msg}\n<|assistant|>\n"

def ask_llama(user_msg):
    print("Asking llama...")
    return ollama.generate(model='llama3.1:8b',
                           prompt=get_prompt(user_msg))['response']



