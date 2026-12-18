from fastapi import FastAPI

from backend.tool_calling import search_web
from backend.db_calling import database_search

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Basic Tool Calling Application is running"}


@app.post("/web-search")
def web_search(data: dict):

    question = data["question"]

    result = search_web(question)

    return {"result": result}


@app.post("/db-query")
def db_query(data: dict):

    question = data["question"]

    result = database_search(question)

    return {"result": result}