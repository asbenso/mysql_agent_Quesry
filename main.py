#!/usr/bin/env python3
"""
Main entry point for the MySQL Natural Language Query Agent
"""
import re
import google.genai
from nlq_db_agent.config import settings
from nlq_db_agent.tools import execute_readonly_sql
from nlq_db_agent.prompts import SYSTEM_INSTRUCTIONS


def extract_sql_from_response(response: str) -> str:
    """
    Extract SQL query from the AI response.
    Handles responses with markdown code blocks or plain SQL.
    """
    # Try to extract SQL from markdown code blocks first
    sql_pattern = r'```(?:sql)?\s*\n(.*?)\n```'
    match = re.search(sql_pattern, response, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    
    # If no code block, try to find SELECT statement
    select_pattern = r'^select\s+.*$'
    lines = response.split('\n')
    sql_lines = []
    in_query = False
    
    for line in lines:
        if re.search(r'^\s*select\b', line, re.IGNORECASE):
            in_query = True
        if in_query:
            # Stop at markdown or explanation markers
            if line.strip().startswith('**') or line.strip().startswith('--'):
                break
            if line.strip():
                sql_lines.append(line)
    
    if sql_lines:
        return '\n'.join(sql_lines).strip()
    
    return response.strip()


def run_agent(user_query: str) -> tuple[str, str]:
    """
    Run the agent with a user query.
    
    Args:
        user_query: Natural language question about the database
        
    Returns:
        Tuple of (AI response, extracted SQL)
    """
    # Create client with API key
    client = google.genai.Client(api_key=settings.google_api_key)
    
    # Send message to the model
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"{SYSTEM_INSTRUCTIONS}\n\nUser query: {user_query}",
    )
    
    return response.text, extract_sql_from_response(response.text)


def main():
    """Run the agent with a sample query"""
    print("🤖 MySQL NLQ Agent Started")
    print("-" * 60)
    
    # Example query - you can modify this
    user_query = "Show me all employees with their job titles and salaries"
    
    print(f"Query: {user_query}\n")
    
    try:
        response, sql = run_agent(user_query)
        print("-" * 60)
        print("AI Response:")
        print(response)
        
        # Execute the extracted SQL
        if sql and "SELECT" in sql.upper():
            print("\n" + "-" * 60)
            print("Executing SQL:")
            print(sql)
            print()
            
            try:
                result = execute_readonly_sql(sql)
                print(f"✅ Query executed successfully!")
                print(f"Rows returned: {len(result.get('rows', []))}")
                print(f"Columns: {result.get('columns', [])}")
                
                if result.get('rows'):
                    print("\nData:")
                    for row in result['rows']:
                        print(f"  {row}")
            except Exception as e:
                print(f"❌ Error executing SQL: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()




