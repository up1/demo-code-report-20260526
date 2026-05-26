# AI Report Generation Web Application

A Flask-based web application that uses OpenAI's GPT-4o to convert natural language queries into SQL and execute them against a SQLite database.

## Features

- **Natural Language to SQL**: Convert plain English questions into SQL queries using OpenAI's GPT-4o model
- **Dynamic Report Generation**: Execute generated SQL queries and display results in a beautiful web interface
- **Modern UI**: Clean, professional interface with Tailwind CSS and Material Design icons
- **Real-time Feedback**: Loading states and error handling for a smooth user experience

## Technology Stack

- **Backend**: Flask (Python web framework)
- **AI**: OpenAI API (GPT-4o model)
- **Database**: SQLite
- **Frontend**: HTML, CSS (Tailwind CSS), JavaScript
- **Design**: Material Design 3 color system

## Prerequisites

- Python 3.7 or higher
- OpenAI API key
- SQLite database (`test_db.db`)

## Installation

1. **Navigate to the web directory**:
   ```bash
   cd web
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your OpenAI API key**:
   ```bash
   export OPENAI_API_KEY='your-api-key-here'
   # On Windows: set OPENAI_API_KEY=your-api-key-here
   ```

## Database Setup

The application expects a SQLite database named `test_db.db` in the web directory. 

### Sample Database Structure

The included database contains an `employees` table with the following structure:

```sql
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER
)
```

Sample data:
- John Doe, Sales, $50,000
- Jane Smith, Engineering, $75,000
- Mike Johnson, Sales, $60,000
- Emily Brown, Engineering, $80,000
- David Lee, Marketing, $55,000

## Usage

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Enter a natural language query**, for example:
   - "List all employees in the Sales department with a salary greater than 55000."
   - "Show me all employees in the Engineering department."
   - "Find employees with the highest salary."
   - "Count how many employees are in each department."

4. **Click "Generate Report"** and view the results

## How It Works

1. **User Input**: User enters a natural language query in the textarea
2. **OpenAI Processing**: The query is sent to OpenAI GPT-4o along with the database schema
3. **SQL Generation**: OpenAI generates an appropriate SQL query
4. **Query Execution**: The generated SQL is executed against the SQLite database
5. **Results Display**: Results are formatted and displayed in a table on the web page

## API Endpoints

### `GET /`
Renders the main application page

### `POST /generate-report`
Generates a report based on user query

**Request Body**:
```json
{
    "query": "Your natural language question here"
}
```

**Response**:
```json
{
    "success": true,
    "sql_query": "SELECT * FROM employees WHERE...",
    "data": [...],
    "columns": [...],
    "schema": "..."
}
```

### `GET /schema`
Returns the database schema

**Response**:
```json
{
    "success": true,
    "schema": "CREATE TABLE EMPLOYEES (...)"
}
```

## Project Structure

```
web/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── test_db.db            # SQLite database
└── templates/
    └── index.html        # Frontend UI
```

## Troubleshooting

### Database Not Found
Ensure `test_db.db` is in the `web` directory. The application will print a warning if the database is not found.

### OpenAI API Errors
- Verify your API key is set correctly
- Check your OpenAI account has sufficient credits
- Ensure you have access to the GPT-4o model

### Port Already in Use
If port 5000 is already in use, modify the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to desired port
```

## Security Notes

- Never commit your OpenAI API key to version control
- Use environment variables for sensitive configuration
- In production, disable debug mode and use a production WSGI server (e.g., Gunicorn)

## Example Queries

Try these natural language queries:

1. "List all employees in the Sales department with a salary greater than 55000."
2. "Show me the names and salaries of employees in Engineering."
3. "What is the average salary by department?"
4. "Find the employee with the highest salary."
5. "How many employees work in each department?"

## License

This project is for demonstration purposes.

## Support

For issues or questions, please refer to the documentation or create an issue in the repository.
