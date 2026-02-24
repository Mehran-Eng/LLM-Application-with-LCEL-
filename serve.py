from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
import os
from langserve import add_routes
from dotenv import load_dotenv  
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
model=ChatGroq(model="Gemma2-9B-It",groq_api_key=groq_api_key)

systemtemplate = "translate the following from English into{language}"
prompt_template=ChatPromptTemplate.from_messages([
    ("system",systemtemplate),("user","{text}")])
parser=StrOutputParser()
chain=prompt_template|model|parser
 
 
app=FastAPI(title="langchain server",version="1.0",description="A simple api server for langchain")\
    
add_routes(
    app,
    chain,
    path="/chain"
)

if __name__=="__main__":    
    import uvicorn
    uvicorn.run(app,host="localhost",port=8000)