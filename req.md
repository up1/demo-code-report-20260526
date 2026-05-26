# Report management web

## Technology stack
* Python
* Web framework: Flask
  * https://flask.palletsprojects.com/en/stable/
* Use openai library
  * https://pypi.org/project/openai/

## Features
1. Report generation
   * User fill in data (textarea)
   * User click "Generate Report" button
   * Show report result in web page

## Flow
1. User access the web page use design UI (HTML/CSS/JS) from file report.html
2. User fill in data (textarea)
3. User click "Generate Report" button
4. Web page send data to backend (Flask)
5. Backend receive data and call OpenAI API to generate report
   * OpenAI generate SQL query based on user input and table schema
   * OpenAI execute SQL query and get result
6. Backend send report result back to web page
   * Dydnamic result display in web page
