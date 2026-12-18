# Basic_Tool_Calling# Basic Tool Calling Application

A simple AI-powered application that demonstrates **Tool Calling** and **Database Calling** using Gemini AI, LangChain, FastAPI, Streamlit, and Supabase.

## Features

### 1. Tool Calling
- Accepts natural language questions from users.
- Identifies weather-related questions and retrieves current weather information.
- Uses Tavily for web searching.
- Uses Gemini AI to generate clear answers from search results.

### 2. Database Calling
- Accepts natural language database questions.
- Uses LangChain and Gemini AI to convert questions into SQL queries.
- Connects to Supabase PostgreSQL database.
- Executes SELECT queries and retrieves database records.
- Displays generated SQL queries and database results.

### Database Tables

The application works with four database tables:

| Table | Description |
|---|---|
| students | Stores student information |
| trainers | Stores trainer details |
| courses | Stores available courses |
| enrollments | Stores student enrollment details |

## Technologies Used

- **Python** – Programming language
- **Streamlit** – Frontend interface
- **FastAPI** – Backend framework
- **Google Gemini AI** – AI-powered responses and SQL generation
- **LangChain** – SQL query generation
- **Tavily** – Web search
- **Supabase PostgreSQL** – Database
- **Requests** – HTTP communication
- **Uvicorn** – FastAPI server

## Project Structure

```text
Basic_Tool_Calling/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── tool_calling.py
│   └── db_calling.py
│
├── frontend/
│   └── app.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Srinitha-netha/Basic_Tool_Calling.git
```

### 2. Navigate to the Project Folder

```bash
cd Basic_Tool_Calling
```

### 3. Create a Virtual Environment

```bash
python -m venv env
```

### 4. Activate the Environment

Windows:

```bash
env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API keys and Supabase database connection string:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
SUPABASE_DB_URL=your_supabase_database_url
```

Replace the placeholder values with your actual credentials.

## Run the Application

The application requires two terminals.

### Terminal 1 – Start FastAPI Backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

### Terminal 2 – Start Streamlit Frontend

```bash
streamlit run frontend/app.py
```

Frontend URL:

```text
http://localhost:8501
```

## Example Questions

### Tool Calling

- What is the weather in Hyderabad?
- Search for the latest developments in Artificial Intelligence.
- Explain the applications of machine learning.

### Database Calling

- Show all students.
- List all trainers who teach Python.
- Find courses with a fee below 5000.
- Show all enrollments.
- Display course names and the students enrolled in each course.

## Future Enhancements

- Improve SQL query validation and database access security.
- Add support for more tools.
- Improve database result visualization.
- Add conversation history.
- Enhance the user interface.

## Author

**Srinitha**

GitHub: https://github.com/Srinitha-netha