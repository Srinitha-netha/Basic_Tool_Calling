
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_classic.chains import create_sql_query_chain

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SUPABASE_DB_URL = os.getenv("SUPABASE_DB_URL")



llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GEMINI_API_KEY
)



db = SQLDatabase.from_uri(
    SUPABASE_DB_URL,
    include_tables=["students", "trainers", "courses", "enrollments"]
)



sql_chain = create_sql_query_chain(llm, db)


def database_search(question):

   
    query = sql_chain.invoke({
        "question": question
    })

    query = query.replace("SQLQuery:", "").strip()
    query = query.replace("```sql", "").replace("```", "").strip()

    
    if not query.upper().startswith("SELECT"):
        return {
            "generated_sql": query,
            "columns": [],
            "result": "Only SELECT queries are allowed"
        }

    
    result = db._execute(query)

    
    columns = list(result[0].keys()) if result else []

    
    rows = [list(row.values()) for row in result]

    return {
        "generated_sql": query,
        "columns": columns,
        "result": rows
    }
