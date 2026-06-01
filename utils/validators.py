import re

def is_valid_sql_basic(query):
    """
    Perform a basic sanity check on the query to ensure it's not totally empty 
    or completely devoid of SQL keywords before sending to the API.
    """
    query = query.strip()
    if not query:
        return False, "Query is empty."
        
    if len(query) < 5:
        return False, "Query is too short."

    # Basic check for common SQL keywords (case-insensitive)
    common_keywords = r'\b(SELECT|INSERT|UPDATE|DELETE|CREATE|ALTER|DROP|WITH)\b'
    if not re.search(common_keywords, query, re.IGNORECASE):
        return False, "Does not appear to be a standard SQL query (Missing SELECT, INSERT, UPDATE, etc.)."

    return True, "Valid"
