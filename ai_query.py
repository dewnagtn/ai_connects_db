import os
import openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")  # Store your API key in .env

def generate_sql(nl_query):
    response = openai.ChatCompletion.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": f"Convert to SQL (PostgreSQL) only SELECT queries: {nl_query}"}]
    )
    sql_query = response['choices'][0]['message']['content']
    return sql_query

# Example usage
query = "Get all users older than 25"
sql = generate_sql(query)
print("Generated SQL:", sql)
