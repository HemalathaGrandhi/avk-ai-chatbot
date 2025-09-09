# AI Chatbot for Customer Support (AVK Demo)

## Overview
This project is a lightweight FAQ chatbot for customer support. It uses TF-IDF + cosine similarity to answer user questions from a predefined FAQ dataset. A Spring Boot proxy shows how Java can integrate with the Python ML API. The frontend is a minimal chat UI.

## Tech stack
- Python (Flask) - Chatbot API
- Scikit-learn TF-IDF - Fast FAQ matching
- Java (Spring Boot) - Proxy microservice
- HTML/JS - Minimal frontend
- Docker & Docker Compose - Local deployment

## Quick start (with Docker)
1. Build and run:
   ```bash
   docker-compose build
   docker-compose up
   ```
2. Open UI in browser:
   - http://localhost:5000/ (served by Python static files, which call the Java proxy at http://localhost:8080/chat)

## Run locally without Docker
1. Python API:
   ```bash
   cd python-chatbot
   pip install -r requirements.txt
   python app.py
   ```
2. Java:
   - Build with Maven:
     ```bash
     cd java-proxy
     mvn clean package
     java -jar target/chat-proxy-1.0.0.jar
     ```
3. Open `python-chatbot/static/index.html` in browser and edit `chat.js` API URL if necessary.

## Make it your own
- Update `faqs.json` with AVK-specific FAQs.
- Adjust `SIMILARITY_THRESHOLD` in `app.py` for match sensitivity.
- Replace fallback with escalation workflow (email, ticket creation, etc).

## Resume line
**AI Chatbot for Customer Support** — Built a TF-IDF based FAQ chatbot using Flask and scikit-learn; created a Spring Boot proxy for Java integration; added a web chat UI. Deployed via Docker; useful for automating client support and FAQs.
