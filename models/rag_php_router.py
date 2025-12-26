def detect_topic(php_code: str) -> str:
    php_code_lower = php_code.lower()

    # ---------- SQL Security & Injection ----------
    sql_indicators = ["select ", "insert ", "update ", "delete ", "pdo", "mysqli", "prepare(", "query("]
    if any(token in php_code_lower for token in sql_indicators):
        return "sql_security"

    # ---------- Object-Oriented PHP (Classes & Functions) ----------
    oop_indicators = ["class ", "interface ", "trait ", "public ", "private ", "protected ", "function "]
    if any(token in php_code_lower for token in oop_indicators):
        return "oop_standards"

    # ---------- Error Handling / Try Catch ----------
    if "try" in php_code_lower and "catch" in php_code_lower:
        return "error_handling"

    # ---------- ARRAY Detection (Newly Added) ----------
    array_indicators = ["array(", "[", "]", "=>", "$_post", "$_get", "$_server", "$_request", "$_files", "$_session"]
    if any(token in php_code_lower for token in array_indicators):
        return "array_best_practices"

    # ---------- Fallback ----------
    return "array_best_practices"

