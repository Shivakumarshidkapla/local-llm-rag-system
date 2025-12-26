

def detect_topics(php_code: str) -> list[str]:
    topics = []
    code = php_code.lower()

    # ---------- SQL Security & Injection ----------
    if any(t in code for t in [
        "select ", "insert ", "update ", "delete ", 
        "pdo", "mysqli", "prepare(", "query("
    ]):
        topics.append("sql_security")

    # ---------- Weak / Unsafe Array Usage ----------
    if any(t in code for t in [
        "array(", "[", "]", "=>",
        "$_post", "$_get", "$_request",
        "$_files", "$_server", "$_session"
    ]):
        topics.append("array_best_practices")

    # ---------- Object-Oriented Standards ----------
    if any(t in code for t in [
        "class ", "interface ", "trait ",
        "public ", "private ", "protected ",
        "function "
    ]):
        topics.append("oop_standards")

    # ---------- Error Handling ----------
    if "try" in code and "catch" in code:
        topics.append("error_handling")

    # ---------- Default ----------
    if not topics:
        topics.append("general_php_review")

    return topics



php_code = '''<?php 
class UserService {
    public function login() {
    $_GET['id'];
"SELECT * FROM users WHERE id = $id";
    }
}
'''

print(detect_topics(php_code))