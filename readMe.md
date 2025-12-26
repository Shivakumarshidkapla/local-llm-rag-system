🛡️ PHP Secure Code Analyzer (RAG + LM Studio)

This project analyzes PHP code to detect:

weak coding standards

security vulnerabilities

SQL injection risks

unsafe array usage

poor OOP practices

missing error-handling

It uses a RAG (Retrieval Augmented Generation) pipeline with a locally-hosted LLM in LM Studio.

The model does not guess rules — it retrieves guidance from curated security rule files and generates a structured review.

----------------------------------------------------------------------------------

🚀 How It Works

PHP file is read from /vul

The script detects relevant topics (SQL, Arrays, OOP, Error handling)

Matching rule files are loaded from /data

Rules are embedded & searched using FAISS

Retrieved rules + PHP code are sent to LM Studio

The LLM produces:

violated rule name

explanation of risk

secure corrected PHP snippet

----------------------------------------------------------------------------------

🧠 Tech Used

Python

LangChain + FAISS

Sentence-Transformers embeddings

LM Studio (local LLM)

Meta-LLaMA-3-8B-Instruct

▶️ Run

Start LM Studio → enable local server at:

http://localhost:1234/v1


Install dependencies:

pip install langchain faiss-cpu sentence-transformers openai


Run analyzer:

python3 models/rag_engine.py

📂 Rule Categories

php_sql_injection_rules.txt

php_array_best_practices.txt

php_oop_standards.txt

php_error_handling_rules.txt

Multiple topics can be detected in a single file.

----------------------------------------------------------------------------------

🎯 Purpose

This project was built to:

practice secure code review

explore RAG-based LLM analysis

evaluate PHP coding standards & vulnerabilities
