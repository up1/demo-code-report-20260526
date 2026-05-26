from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import sqlite3
import os

app = Flask(__name__)

# Set up the OpenAI API client
client = OpenAI()  # Assumes OPENAI_API_KEY environment variable is set
MODEL_NAME = "gpt-4o"  # Using GPT-4o model

# Database path
DB_PATH = os.path.join(os.path.dirname(__file__), "test_db.db")


def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # This enables column access by name
    return conn


def get_database_schema():
    """Get the schema of all tables in the database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get all tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    
    schema_str = ""
    for table in tables:
        table_name = table[0]
        # Get table info
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        
        schema_str += f"CREATE TABLE {table_name.upper()} (\n"
        schema_str += ",\n".join([f"  {col[1]} {col[2]}" for col in columns])
        schema_str += "\n)\n\n"
    
    conn.close()
    return schema_str.strip()


def ask_openai(query, schema):
    """Send a query to OpenAI and get the SQL response"""
    prompt = f"""Here is the schema for a database:

{schema}

Given this schema, can you output a SQL query to answer the following question? 
Only output the SQL query and nothing else.

Question: {query}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=2048
    )
    return response.choices[0].message.content


def execute_sql_query(sql_query):
    """Execute SQL query and return results"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(sql_query)
        results = cursor.fetchall()
        
        # Convert results to list of dictionaries
        columns = [description[0] for description in cursor.description] if cursor.description else []
        data = []
        for row in results:
            data.append(dict(zip(columns, row)))
        
        conn.close()
        return {"success": True, "data": data, "columns": columns}
    except sqlite3.Error as e:
        conn.close()
        return {"success": False, "error": str(e)}


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/generate-report', methods=['POST'])
def generate_report():
    """Generate report based on user input"""
    try:
        data = request.get_json()
        user_query = data.get('query', '')
        
        if not user_query:
            return jsonify({
                "success": False,
                "error": "Query cannot be empty"
            }), 400
        
        # Get database schema
        schema = get_database_schema()
        
        # Ask OpenAI to generate SQL
        sql_query = ask_openai(user_query, schema)
        
        # Clean up the SQL query (remove markdown code blocks if present)
        sql_query = sql_query.replace("```sql", "").replace("```", "").strip()
        
        # Execute the SQL query
        result = execute_sql_query(sql_query)
        
        if result["success"]:
            return jsonify({
                "success": True,
                "sql_query": sql_query,
                "data": result["data"],
                "columns": result["columns"],
                "schema": schema
            })
        else:
            return jsonify({
                "success": False,
                "error": result["error"],
                "sql_query": sql_query
            }), 500
            
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/schema', methods=['GET'])
def get_schema():
    """Get database schema"""
    try:
        schema = get_database_schema()
        return jsonify({
            "success": True,
            "schema": schema
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == '__main__':
    # Check if database exists
    if not os.path.exists(DB_PATH):
        print(f"Warning: Database not found at {DB_PATH}")
    else:
        print(f"Database found at {DB_PATH}")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
