import os
import uvicorn
from dotenv import load_dotenv, find_dotenv

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

from langserve import add_routes

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
_ = load_dotenv(find_dotenv())

groq_api_key = os.environ["GROQ_API_KEY"]

# --------------------------------------------------
# FastAPI App
# --------------------------------------------------
app = FastAPI(
    title="AI Translator API",
    version="1.0",
    description="Translator using LangServe + Groq",
)

# --------------------------------------------------
# Enable CORS (for Streamlit / browser)
# --------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# Groq LLM (WORKING MODEL)
# --------------------------------------------------
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    groq_api_key=groq_api_key,
)

# --------------------------------------------------
# Prompt + Parser
# --------------------------------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", "Translate the following text into {language}:"),
    ("user", "{text}")
])

parser = StrOutputParser()

# --------------------------------------------------
# Chain
# --------------------------------------------------
chain = prompt | llm | parser

# --------------------------------------------------
# LangServe Route
# --------------------------------------------------
add_routes(
    app,
    chain,
    path="/chain",
)

# --------------------------------------------------
# Run server
# --------------------------------------------------
if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
