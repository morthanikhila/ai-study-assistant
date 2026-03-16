# AI Study Assistant 📚🤖

An AI-powered assistant that allows users to ask questions about a PDF document.

The system loads a PDF, converts the text into vector embeddings, and retrieves the most relevant content based on user queries.

---

## Features

• Load PDF notes  
• Ask questions about the document  
• Semantic search using embeddings  
• Fast retrieval using vector database  

---

## Technologies Used

Python  
LangChain  
FAISS  
HuggingFace Embeddings  
PyPDFLoader  

---

## Project Structure

ai-study-assistant
│
├── main.py
├── notes.pdf
├── README.md
├── requirements.txt

---

## Run the project


python main.py

Example question:


What is Maximum Likelihood Estimation?


---

## How it works

1. PDF is loaded
2. Text is split into chunks
3. HuggingFace converts text to embeddings
4. FAISS stores vectors
5. Query is matched with similar document sections

---

## Future Improvements

• Chat interface  
• Multiple PDF support  
• LLM summarization  

---

## Author

Nikhila

pip freeze > requirements.txt