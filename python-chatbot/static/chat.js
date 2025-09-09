const API_URL = "http://localhost:8080/chat";
const messagesEl = document.getElementById("messages");
const inputEl = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");

function appendMessage(text, cls="bot") {
  const div = document.createElement("div");
  div.className = `msg ${cls}`;
  div.innerText = text;
  messagesEl.appendChild(div);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

async function sendMessage() {
  const message = inputEl.value.trim();
  if (!message) return;
  appendMessage(message, "user");
  inputEl.value = "";
  appendMessage("...", "bot");

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ message })
    });
    const data = await response.json();
    const temp = Array.from(messagesEl.children).filter(e => e.innerText === "...");
    if (temp.length) temp[temp.length - 1].remove();
    if (response.ok) {
      appendMessage(data.reply || "Sorry, no answer available.", "bot");
    } else {
      appendMessage("Error: " + (data.error || "Server error"), "bot");
    }
  } catch (err) {
    const temp = Array.from(messagesEl.children).filter(e => e.innerText === "...");
    if (temp.length) temp[temp.length - 1].remove();
    appendMessage("Could not reach server. " + err.message, "bot");
  }
}

sendBtn.addEventListener("click", sendMessage);
inputEl.addEventListener("keydown", (e) => { if (e.key === "Enter") sendMessage(); });
appendMessage("Hello! I'm AVK's support assistant. Ask me about services, locations, careers, and more.");