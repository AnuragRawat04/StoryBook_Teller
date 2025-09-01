from langchain_groq import ChatGroq
from langchain.chains import LLMChain
from .prompt_template import PROMPT
from src.config import GROQ_API_KEY

def generate_story(prompt_text: str,char_names:str)->str:
    llm=ChatGroq(model='openai/gpt-oss-20b')
    response = PROMPT | llm

    # Execute with inputs:
    return response.invoke({"prompt": prompt_text, "characters": char_names})