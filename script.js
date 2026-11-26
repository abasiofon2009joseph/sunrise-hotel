// ========== CONNECT TO PAGE ELEMENTS ==========
// The names in quotes must match the ids in index.html
const chat = document.getElementById("chat");              // the chat window
const chatBody = document.getElementById("chatBody");      // area where messages appear
const input = document.getElementById("messageInput");     // the typing box
const launcher = document.getElementById("launcher");      // the "Chat with us" button
const closeBtn = document.getElementById("closeChat");     // the X button

// Address of the Python backend (must match the route in app.py)
const API_URL = "http://127.0.0.1:5000/api/chat";


// ========== OPEN AND CLOSE THE CHAT ==========

// Open the chat and hide the "Chat with us" button
function openChat() {
    chat.classList.add("open");
    launcher.classList.add("hidden");
}

// Close the chat and bring back the "Chat with us" button
function closeChat() {
    chat.classList.remove("open");
    launcher.classList.remove("hidden");
}

// Run the functions above when the buttons are clicked
launcher.addEventListener("click", openChat);
closeBtn.addEventListener("click", closeChat);


// ========== MESSAGES ==========

// Add a message bubble to the chat
// type is "user" (the visitor) or "bot" (the assistant)
function addMessage(text, type) {
    const div = document.createElement("div");
    div.className = "msg " + type;
    div.textContent = text;
    chatBody.appendChild(div);
    chatBody.scrollTop = chatBody.scrollHeight;   // scroll down to the newest message
}

// The assistant's reply: sends the message to the Python backend
// and shows whatever Python sends back
async function reply(text) {
    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text })   // Python reads this as "message"
        });

        const data = await response.json();
        addMessage(data.reply, "bot");                // Python returns it as "reply"
    } catch (error) {
        addMessage("Sorry, I can't reach the hotel system right now.", "bot");
    }
}

// Send what the visitor typed
function sendMessage() {
    const text = input.value.trim();
    if (!text) return;            // do nothing if the box is empty
    addMessage(text, "user");     // show the visitor's message
    input.value = "";             // clear the typing box
    reply(text);                  // ask the backend for the assistant's reply
}

// Send when the Send button is clicked or Enter is pressed
document.getElementById("sendBtn").addEventListener("click", sendMessage);
input.addEventListener("keydown", e => {
    if (e.key === "Enter") sendMessage();
});


// ========== QUICK OPTION BUTTONS ==========
// Makes "View our rooms", "Check room prices", etc. work
document.querySelectorAll(".option-btn").forEach(btn => {
    btn.addEventListener("click", () => {
        addMessage(btn.textContent, "user");   // show the clicked option as a message
        reply(btn.textContent);                // the backend replies
    });
});