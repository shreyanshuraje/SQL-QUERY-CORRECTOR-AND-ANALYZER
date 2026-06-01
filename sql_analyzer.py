from api_handler import APIHandler
import sqlparse

class SQLAnalyzer:
    def __init__(self):
        self.api = APIHandler()

    def format_query(self, query):
        """Format the SQL query nicely."""
        if not query.strip():
            return ""
        try:
            return sqlparse.format(query, reindent=True, keyword_case='upper')
        except Exception:
            return query

    def analyze_and_correct(self, query):
        """Send the query to NVIDIA NIM to detect errors and suggest corrections."""
        prompt = f"""
Analyze the following SQL query for any syntax or logical errors. 
If there are errors, explain them clearly and provide the corrected query.
Also, provide beginner-friendly guidance on why the error happened.

Format your response exactly using these Markdown headings:
### 🚨 Error Analysis
(Explain what is wrong, if anything)

### ✅ Corrected Query
```sql
(The corrected SQL query here)
```

### 💡 Explanation
(Step-by-step beginner friendly explanation of the fix and best practices)

SQL Query to analyze:
```sql
{query}
```
"""
        return self.api.generate_response(prompt, temperature=0.1)

    def generate_alternatives(self, query):
        """Generate alternative ways to write the same logic."""
        prompt = f"""
Given the following SQL query, generate at least 2 alternative ways to write it (e.g., using CTEs, subqueries, different JOINs, etc.).

Format each alternative exactly using these Markdown headings:

### Alternative 1: [Name of Approach]
**SQL Syntax:**
```sql
(SQL query here)
```
**Explanation:** (Why this works)
**Advantages:** (Pros of this approach)
**Disadvantages:** (Cons of this approach)
**Performance notes:** (How it impacts performance)

### Alternative 2: [Name of Approach]
...and so on.

Original SQL Query:
```sql
{query}
```
"""
        return self.api.generate_response(prompt, temperature=0.3)
