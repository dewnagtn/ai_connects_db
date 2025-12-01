from db_connect import cursor
from model import generate_sql

def ask_ai(nl_query):
    sql_query = generate_sql(nl_query)
    
    # Safety check: only allow SELECT queries
    if "select" not in sql_query.lower():
        return {"error": "Only SELECT queries are allowed."}
    
    cursor.execute(sql_query)
    results = cursor.fetchall()
    return {"sql": sql_query, "results": results}

# Add this at the bottom to actually run something
if __name__ == "__main__":
    while True:
        query = input("Enter your question (or 'exit' to quit): ")
        if query.lower() == "exit":
            break
        answer = ask_ai(query)
        print(answer)
