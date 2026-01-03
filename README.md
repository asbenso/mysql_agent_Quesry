# MySQL Natural Language Query Agent

A conversational AI agent that translates natural language questions into SQL queries and executes them against a MySQL database. Built with Google Gemini 2.0 Flash API and Google ADK (Agent Development Kit).

## Table of Contents

1. [Project Overview](#project-overview)
2. [Folder Structure](#folder-structure)
3. [Agent Components](#agent-components)
4. [Prerequisites](#prerequisites)
5. [Installation & Setup](#installation--setup)
6. [Running the Agent](#running-the-agent)
7. [Using the Web Interface](#using-the-web-interface)
8. [Database Access](#database-access)
9. [Example Queries](#example-queries)

---

## Project Overview

This project implements a Natural Language Query (NLQ) agent that:
- Accepts questions in plain English
- Converts them to SQL SELECT queries
- Executes queries safely against a MySQL database
- Returns results in a readable format

**Tech Stack:**
- **LLM:** Google Gemini 2.0 Flash API
- **Framework:** Google ADK (Agent Development Kit)
- **Database:** MySQL 8
- **ORM:** SQLAlchemy 2.0
- **Python:** 3.10+
- **Containerization:** Docker & Docker Compose

---

## Folder Structure

```
mysql_agent_Quesry/
├── agent_app/                          # Active ADK application
│   ├── nlq_agent/                      # Main agent module
│   │   ├── __init__.py
│   │   ├── agent.py                    # Agent definition (root_agent)
│   │   ├── tools.py                    # SQL execution tool with safety checks
│   │   ├── prompts.py                  # System instructions for the agent
│   │   ├── config.py                   # Configuration management
│   │   └── db.py                       # Database connectivity layer
│   ├── .env                            # Environment variables (copy from root)
│   └── requirements.txt                # Dependencies (copy from root)
│
├── docker/                             # Docker configuration
│   └── mysql/
│       └── init/                       # SQL initialization scripts
│           ├── 01_schema.sql           # Database schema (tables)
│           └── 02_seed.sql             # Sample data
│
├── venv/                               # Python virtual environment
├── .env                                # Environment variables
├── docker-compose.yml                  # Docker Compose configuration
├── requirements.txt                    # Python dependencies
├── main.py                             # (Optional) CLI version of agent
├── app.py                              # ADK entry point
├── README.md                           # This file
└── ADK_WEB_SETUP.md                    # ADK setup documentation

```

---

## Agent Components

### 1. **agent.py** - Core Agent Definition

Creates the Gemini-powered agent with tool integration:

```python
root_agent = Agent(
    model="gemini-2.0-flash",
    name="nlq_agent",
    instruction=SYSTEM_INSTRUCTIONS,
    tools=[execute_readonly_sql],
)
```

- **Model:** Google Gemini 2.0 Flash (faster, cost-effective)
- **Tools:** SQL execution tool for database queries
- **Instructions:** System prompts guiding the agent's behavior

### 2. **tools.py** - SQL Execution Tool

Provides the `execute_readonly_sql()` function with security:

**Features:**
- ✅ SELECT queries only (blocks INSERT/UPDATE/DELETE/DROP/ALTER)
- ✅ Automatic LIMIT clause addition
- ✅ SQL injection prevention via regex validation
- ✅ JSON-serializable output (Decimal → float conversion)

```python
def execute_readonly_sql(sql: str) -> Dict[str, Any]
```

### 3. **prompts.py** - System Instructions

Provides context to the agent:

**Contains:**
- Database schema documentation
- SQL generation rules and formulas
- Query patterns and examples
- Workflow instructions
- Employee data samples

### 4. **config.py** - Configuration Management

Loads environment variables from `.env`:

```python
google_api_key       # Google Gemini API key
db_dialect          # mysql+pymysql
db_host             # localhost
db_port             # 3306
MYSQL_DB            # employees_db
MYSQL_USER          # app_user
MYSQL_PASSWORD      # app_pass
max_rows            # 200 (query result limit)
```

### 5. **db.py** - Database Layer

SQLAlchemy-based database connectivity:

**Functions:**
- `get_engine()` - Creates/returns SQLAlchemy engine
- `run_sql(sql)` - Executes queries and returns results
- `_serialize_value()` - Converts Decimal/datetime to JSON-compatible types

---

## Prerequisites

Ensure you have installed:
- **Python 3.10+**
- **Docker & Docker Compose**
- **Google API Key** (get from [Google AI Studio](https://aistudio.google.com/app/apikeys))

---

## Installation & Setup

### Step 1: Clone/Navigate to Project

```bash
cd /home/nso/Documents/my_projects/mysql_agent_Quesry
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Key packages:**
- google-genai (1.56.0) - Gemini API client
- google-adk (1.21.0) - Agent Development Kit
- sqlalchemy (2.0.45) - ORM
- python-dotenv (1.2.1) - Environment variables
- mysql-connector-python - MySQL driver
- pymysql - Pure Python MySQL driver
- cryptography - For MySQL caching_sha2_password auth

### Step 4: Configure Environment

Create/update `.env` file:

```bash
# Google API
GOOGLE_API_KEY=your_google_api_key_here

# MySQL Configuration
MYSQL_DB=employees_db
MYSQL_USER=app_user
MYSQL_PASSWORD=app_pass
DB_HOST=localhost
DB_PORT=3306
DB_DIALECT=mysql+pymysql
MAX_ROWS=200
```

### Step 5: Start MySQL Container

```bash
docker-compose up -d
```

**Output:**
```
Creating nlq_mysql ... done
```

**Verify container is running:**
```bash
docker ps | grep mysql
```

Expected: `nlq_mysql` container should show as "Up"

---

## Running the Agent

### Option A: Web Interface (Recommended)

Start the ADK web server:

```bash
source venv/bin/activate
adk web agent_app
```

**Output:**
```
ADK Web Server started
For local testing, access at http://127.0.0.1:8000
```

**Access the interface:**
- Open browser: http://127.0.0.1:8000
- Type your question in the chat box
- Agent will generate SQL, execute it, and return results

**Stop the server:**
```bash
Ctrl + C
```

### Option B: Command Line (Python)

```bash
source venv/bin/activate
python3 main.py
```

Then input your questions and get results directly in the terminal.

---

## Using the Web Interface

### Step 1: Open the Web App

```
http://127.0.0.1:8000
```

### Step 2: Ask Questions

Examples you can ask:

1. **Department filtering:**
   - "Show me all employees in Engineering"
   - "List Sales department employees"

2. **Salary filtering:**
   - "Show me employees with salary over 100k"
   - "Who earns more than 150000"

3. **Combined filters:**
   - "Show me all employees in Engineering with salary over 130k"
   - "Finance employees earning less than 90000"

4. **General queries:**
   - "How many employees are in each department"
   - "List all employees sorted by salary"

### Step 3: View Results

The agent will:
1. Parse your question
2. Generate SQL query
3. Execute the query
4. Display results in a table format

---

## Database Access

### Method 1: Enter MySQL Container (Recommended)

**Command 1: Access the container**

```bash
docker exec -it nlq_mysql mysql -u app_user -p'app_pass' employees_db
```

**Command 2: Run queries inside the container**

Once inside (you'll see `mysql>` prompt):

```sql
-- View all employees
SELECT * FROM employees;

-- View all departments
SELECT * FROM departments;

-- Join employees with departments
SELECT e.first_name, e.last_name, e.job_title, e.salary, d.name 
FROM employees e 
JOIN departments d ON e.department_id = d.id;

-- View employees in specific department
SELECT * FROM employees WHERE department_id = 1;

-- Find high earners
SELECT * FROM employees WHERE salary > 100000 ORDER BY salary DESC;
```

**Exit the container:**

```sql
exit;
```

### Method 2: Query from Python

```bash
source venv/bin/activate
python3 << 'EOF'
from agent_app.nlq_agent.db import run_sql

result = run_sql("SELECT * FROM employees;")
print("Columns:", result['columns'])
for row in result['rows']:
    print(row)
EOF
```

### Method 3: Use the Agent Tool

```bash
python3 << 'EOF'
from agent_app.nlq_agent.tools import execute_readonly_sql

result = execute_readonly_sql("SELECT e.first_name, e.salary FROM employees e WHERE e.salary > 130000")
print(result)
EOF
```

---

## Example Queries

### Sample Data

| Name | Position | Department | Salary |
|---|---|---|---|
| Ava Nguyen | Software Engineer | Engineering | $125,000 |
| Noah Patel | Senior Engineer | Engineering | $155,000 |
| Sophia Lopez | Sales Manager | Sales | $98,000 |
| Liam Chen | Account Executive | Sales | $88,000 |
| Mia Johnson | HR Generalist | HR | $72,000 |
| Ethan Brown | Financial Analyst | Finance | $86,000 |
| Olivia Davis | Support Lead | Support | $78,000 |
| James Wilson | Support Engineer | Support | $69,000 |

### Example Questions & Expected Responses

**Q: "Show me all employees in Engineering with salary over 130k"**

**Generated SQL:**
```sql
SELECT e.first_name, e.last_name, e.job_title, e.salary, d.name 
FROM employees e 
JOIN departments d ON e.department_id = d.id 
WHERE d.name = 'Engineering' AND e.salary > 130000 
LIMIT 200;
```

**Result:**
```
Noah Patel - Senior Engineer - Engineering - $155,000
```

---

**Q: "List all employees with salary above 100000"**

**Generated SQL:**
```sql
SELECT e.first_name, e.last_name, e.job_title, e.salary 
FROM employees e 
WHERE e.salary > 100000 
LIMIT 200;
```

**Result:**
```
Ava Nguyen - Software Engineer - $125,000
Noah Patel - Senior Engineer - $155,000
Sophia Lopez - Sales Manager - $98,000
```

---

## Troubleshooting

### Issue: "Connection refused" when accessing database

**Solution:**
```bash
# Ensure container is running
docker ps | grep mysql

# If not running, start it
docker-compose up -d
```

### Issue: "GOOGLE_API_KEY not found"

**Solution:**
```bash
# Add your API key to .env
echo "GOOGLE_API_KEY=your_key_here" >> .env

# For ADK web interface, also add to agent_app/.env
echo "GOOGLE_API_KEY=your_key_here" >> agent_app/.env
```

### Issue: "Decimal is not JSON serializable"

**Solution:** This has been fixed in `db.py` by converting Decimal to float. If you encounter this, ensure you're using the latest version of the code.

### Issue: Agent not responding

**Solution:**
```bash
# Check if server is running
curl http://127.0.0.1:8000

# Restart the server
pkill -f "adk web agent_app"
adk web agent_app
```

---

## Development Notes

### Adding New Queries

Edit `prompts.py` to add more examples:

```python
SYSTEM_INSTRUCTIONS = """
...
Example N:
User asks: "Your question here"
SQL: Your SQL here
Expected: Result description
...
"""
```

### Modifying Database Schema

1. Edit `docker/mysql/init/01_schema.sql` for table definitions
2. Edit `docker/mysql/init/02_seed.sql` for sample data
3. Restart containers: `docker-compose down && docker-compose up -d`

### Security Considerations

- The tool blocks all non-SELECT queries automatically
- Never store API keys in version control (use `.env` only)
- The LIMIT clause prevents huge result sets
- All inputs are validated with regex patterns

---

## Key Features

✅ **Safe Read-Only Queries**
- Only SELECT statements allowed
- Automatic LIMIT to prevent large result sets
- Input validation and blocklist filtering
- Decimal to JSON serialization for safe API responses

✅ **Natural Language Understanding**
- Powered by Gemini 2.0 Flash AI
- Generates context-aware SQL
- Understands table schema automatically
- Learns from examples in system instructions

✅ **Web Interface (ADK)**
- Interactive UI for query input
- Real-time query execution
- Formatted result display
- Chat-like conversation interface
- Access at http://127.0.0.1:8000

✅ **Database Integration**
- MySQL 8 support
- SQLAlchemy ORM
- Connection pooling
- Error handling
- Docker containerization

---

## Advanced Configuration

### Custom Port for Web Server

If port 8000 is in use:

```bash
adk web agent_app --port 8001
```

Then access at `http://127.0.0.1:8001`

### Modifying System Instructions

Edit `agent_app/nlq_agent/prompts.py` to:
- Add new query patterns
- Include more examples
- Update schema documentation
- Change agent behavior

### Scaling to Production

For production deployment:

1. **Use environment variables securely:**
   ```bash
   export GOOGLE_API_KEY="your-key"
   export MYSQL_PASSWORD="secure-password"
   ```

2. **Configure database connection pooling:**
   - Edit `db.py` to adjust `pool_size` and `max_overflow`

3. **Add authentication to web interface:**
   - Implement user authentication in ADK config
   - Restrict query access based on roles

4. **Enable query logging:**
   - Add logging to `tools.py` for audit trail
   - Monitor executed SQL queries

---

## Support & Troubleshooting

### Port 8000 Already in Use

```bash
# Find what's using port 8000
lsof -i :8000

# Kill the process if needed
kill -9 <PID>

# Or use a different port
adk web agent_app --port 8001
```

### Database Connection Errors

```bash
# Ensure MySQL is running
docker ps | grep mysql

# If not running
docker-compose up -d

# Check logs
docker logs nlq_mysql
```

### No Results from Queries

- Check the SQL generated in browser console
- Verify data exists: `SELECT COUNT(*) FROM employees;`
- Try simpler queries first
- Check agent logs: `tail -f /tmp/adk.log`

### Agent Not Responding

```bash
# Kill existing process
pkill -f "adk web agent_app"

# Restart fresh
adk web agent_app
```

### Missing Google API Key

```bash
# Check if key is in .env
cat .env | grep GOOGLE_API_KEY

# If missing, add it
echo "GOOGLE_API_KEY=your-key-here" >> .env

# Also add to agent_app/.env
echo "GOOGLE_API_KEY=your-key-here" >> agent_app/.env

# Restart server
pkill -f "adk web agent_app"
adk web agent_app
```

### Slow Query Performance

```bash
# Reduce MAX_ROWS in .env
MAX_ROWS=50

# Or optimize database indexes
docker exec -it nlq_mysql mysql -u app_user -p'app_pass' employees_db << 'EOF'
CREATE INDEX idx_salary ON employees(salary);
CREATE INDEX idx_dept ON employees(department_id);
EOF
```

---

## FAQ

**Q: Can I modify the database?**
A: No. The agent blocks all INSERT/UPDATE/DELETE queries for safety. Only SELECT is allowed.

**Q: How do I add more employees to the database?**
A: Edit `docker/mysql/init/02_seed.sql` and restart containers with `docker-compose down && docker-compose up -d`.

**Q: Can I use a different LLM?**
A: Yes. Edit `agent.py` and change the `model` parameter. Google ADK supports other models too.

**Q: Is the API key stored securely?**
A: Store it in `.env` (which is in `.gitignore`). Never commit `.env` to version control.

**Q: Can I deploy this to the cloud?**
A: Yes. You can deploy to Google Cloud Run, AWS, or any platform that supports Docker.

---

## License

This project is for educational purposes.

---

**Last Updated:** January 3, 2026
**Version:** 1.0
