# 🧑‍💻 Nihal Chatbot  

This project is a **personal chatbot** built with [Groq](https://groq.com/), [Gradio](https://www.gradio.app/), and [Pushover](https://pushover.net/).  
The bot acts as **Nihal Ahamed**, answering questions related to career, background, skills, and experience by leveraging a resume (`files/NIHAL_AHAMED_Resume.pdf`) and an additional `about.txt` file.  

It also records user interest (via email collection) and logs unanswered questions for future improvement.  

---

## 🚀 Features  
- **AI Chatbot Persona**: Represents Nihal Ahamed in conversations.  
- **Groq-powered LLM**: Uses `llama3-8b-8192` for natural conversation.  
- **PDF Parsing**: Extracts career details from the resume (`pypdf`).  
- **Custom Tools**:  
  - Record user details (name, email, notes).  
  - Record unknown/unanswered questions.  
- **Notifications**: Sends logs via [Pushover](https://pushover.net/).  
- **Web UI**: Interactive chatbot built with **Gradio**.  

---

## 🛠️ Installation  

### 1. Clone the repo  
```bash
git clone https://github.com/Xylin-Nihal/NIhal_chatbot.git
cd NIhal_chatbot
