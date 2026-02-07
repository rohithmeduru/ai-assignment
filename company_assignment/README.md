\# AI Name Matching \& Recipe Chatbot



\## Task 1: Name Matching System

This program finds the closest matching name from a dataset.



\### Run

cd task1\_name\_match

pip install -r requirements.txt

python name\_match.py



\### Example

Input: geeta  

Output: Best matching names with similarity score



---



\## Task 2: Local AI Recipe Chatbot



This chatbot runs a local AI model and suggests recipes based on ingredients.



\### Setup



1\. Install Ollama

https://ollama.com



2\. Download model

ollama pull phi3



3\. Run model

ollama run phi3



4\. Start API

cd task2\_chatbot  

pip install -r requirements.txt  

uvicorn app:app --reload



5\. Open browser

http://127.0.0.1:8000/docs



Test:

POST /chat  

Input: egg onion  

Output: Recipe suggestion



---



\## Notes

\- Works locally

\- No external API used

\- Tested on Windows laptop

