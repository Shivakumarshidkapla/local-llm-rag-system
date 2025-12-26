from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from openai import OpenAI


LMSTUDIO_API_BASE = "http://localhost:1234/v1"
MODEL_NAME = "meta-llama-3-8b-instruct"


PHP_CODE_FILE = "../vul/test_general_php_code.php"


TOPIC_RULE_FILES = {
    "sql_security": "../data/php_sql_injection_rules.txt",
    "oop_standards": "../data/php_oop_standards.txt",
    "error_handling": "../data/php_error_handling_rules.txt",
    "array_best_practices": "../data/php_array_best_practices.txt"
}


# ---------------------------------
# Topic Priority (Security First)
# ---------------------------------
TOPIC_PRIORITY = [
    "sql_security",
    "array_best_practices",
    "oop_standards",
    "error_handling",
    "general_php_review"
]


# ---------------------------------
# MULTI-TOPIC DETECTOR
# ---------------------------------
def detect_topics(php_code: str) -> list[str]:
    topics = []
    code = php_code.lower()

    if any(t in code for t in [
        "select ", "insert ", "update ", "delete ",
        "pdo", "mysqli", "prepare(", "query("
    ]):
        topics.append("sql_security")

    if any(t in code for t in [
        "array(", "[", "]", "=>",
        "$_post", "$_get", "$_request",
        "$_files", "$_server", "$_session"
    ]):
        topics.append("array_best_practices")

    if any(t in code for t in [
        "class ", "interface ", "trait ",
        "public ", "private ", "protected ",
        "function "
    ]):
        topics.append("oop_standards")

    if "try" in code and "catch" in code:
        topics.append("error_handling")

    if not topics:
        topics.append("general_php_review")

    # sort topics by priority
    topics = sorted(topics, key=lambda t: TOPIC_PRIORITY.index(t))

    return topics


# ---------------------------------
# LOAD PHP CODE
# ---------------------------------
with open(PHP_CODE_FILE, "r", encoding="utf-8") as f:
    php_code = f.read()


# ---------------------------------
# DETECT MULTIPLE TOPICS
# ---------------------------------
topics = detect_topics(php_code)

print("\n🔎 Detected topics:")
for t in topics:
    print(" •", t)


# ---------------------------------
# LOAD ALL MATCHING RULE FILES
# ---------------------------------
rules_text = ""

for topic in topics:
    if topic in TOPIC_RULE_FILES:
        rules_file = TOPIC_RULE_FILES[topic]

        print(f"\n📄 Loading rules for: {topic}")
        print(f"   → {rules_file}")

        with open(rules_file, "r", encoding="utf-8") as f:
            rules_text += f"\n\n--- {topic.upper()} RULES ---\n\n"
            rules_text += f.read()


# ---------------------------------
# SPLIT RULE TEXT INTO CHUNKS
# ---------------------------------
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

docs = splitter.split_documents([
    Document(page_content=rules_text)
])


# ---------------------------------
# CREATE VECTORSTORE
# ---------------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.from_documents(docs, embeddings)

retriever = vectorstore.as_retriever(search_kwargs={"k": 6})
relevant_docs = retriever.invoke(php_code)

context = "\n\n".join(doc.page_content for doc in relevant_docs)


# ---------------------------------
# CONNECT TO LM STUDIO
# ---------------------------------
client = OpenAI(
    base_url=LMSTUDIO_API_BASE,
    api_key="lm-studio"
)


# ---------------------------------
# FINAL PROMPT
# ---------------------------------
prompt = f"""
You are a PHP secure-code-review expert.

Detected review domains:
{", ".join(topics)}

Analyze the code for:

1) Security vulnerabilities
2) Weak coding standards
3) Violations of best practices
4) OOP structural issues (if applicable)

For each issue, provide:

- Rule violated
- Why it is risky
- Severity (High / Medium / Low)
- Secure fixed PHP code
- Short remediation summary

RAG KNOWLEDGE CONTEXT:
{context}

PHP CODE TO ANALYZE:
{php_code}
"""


response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[
        {"role": "system", "content": "You are a professional PHP security auditor."},
        {"role": "user", "content": prompt}
    ],
    temperature=0.2
)


print("\n===== SECURITY ANALYSIS RESULT =====\n")
print(response.choices[0].message.content)
