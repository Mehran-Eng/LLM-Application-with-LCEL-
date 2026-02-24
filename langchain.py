import os
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")


from langchain_groq import ChatGroq
model=ChatGroq(model="Gemma2-9B-It",groq_api_key=groq_api_key)
from langchain_core.messages import HumanMessage,SystemMessage

messages = [
    SystemMessage(content="translate the following from English  to French"),
    HumanMessage(content="hello! how are you?   ")
]


results=model.invoke(messages)

from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()
parser.invoke(results)
chain=model|parser
chain.invoke(messages)
from langchain_core.prompts import ChatPromptTemplate
generic_prompt = "translate the following into {language}:"
prompt=ChatPromptTemplate.from_messages([
    ("system",generic_prompt),("user","{text}")
])
results=prompt.invoke({"language":"French","text":"hello! how are you?   "})
results.to_messages()
chain=prompt|model|parser
chain.invoke({"language":"French","text":"hello! how are you?   "})