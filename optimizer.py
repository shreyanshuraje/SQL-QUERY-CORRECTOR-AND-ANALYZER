from api_handler import APIHandler

class QueryOptimizer:
    def __init__(self):
        self.api = APIHandler()

    def analyze_performance(self, query):
        """Analyze the query performance and provide optimization tips."""
        prompt = f"""
Analyze the performance of the following SQL query. 

Please provide the analysis in the following Markdown format:

### 📊 Optimization Score
(Give a score out of 100 based on the query's efficiency)

### 🚀 Efficiency Rating
(e.g., Excellent, Good, Fair, Poor)

### 🔍 Performance Bottlenecks
(List any potential bottlenecks like missing indexes, full table scans, unnecessary joins, etc.)

### 🛠️ Optimization Suggestions
(Provide a bulleted list of actionable tips to improve speed and efficiency)

### ⚡ Optimized Query
```sql
(Provide the optimized version of the query if applicable)
```

SQL Query to analyze:
```sql
{query}
```
"""
        return self.api.generate_response(prompt, temperature=0.2)
