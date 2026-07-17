"""
Rule-Based Chatbot — Web Server
================================
Serves the chatbot as a web application on localhost using only
Python standard libraries (http.server + json).

Run:
    python server.py

Then open:
    http://localhost:8000
"""

import os
import json
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler

# ──────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────

HOST = "localhost"
PORT = 8000
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(SCRIPT_DIR, "chat_log.txt")

# ──────────────────────────────────────────────
# Predefined Rules (pattern → response mapping)
# ──────────────────────────────────────────────

RULES = {
    "hello": "Hi! Nice to meet you. 👋",
    "hi": "Hello! How can I help you today?",
    "hey": "Hey there! What's up?",
    "how are you": "I am fine, thanks for asking. 😊",
    "what is your name": "I am a Python Chatbot. 🤖",
    "who created you": "I was created as a Python internship project.",
    "what can you do": "I can answer basic questions and chat with you.",
    "help": "You can ask me things like 'hello', 'how are you', "
            "'what is your name', 'who created you', or 'what can you do'. "
            "Type 'bye' or 'exit' to quit.",
    "thank you": "You're welcome! 😄",
    "thanks": "You're welcome! 😄",
    "bye": "Goodbye! Have a great day. 👋",
    "exit": "Goodbye! Have a great day. 👋",
}

EXIT_COMMANDS = {"bye", "exit"}

# Session state (simple single-user server)
conversation_history = []
message_count = 0


def get_response(user_input):
    """Match input against rules and return the bot's response."""
    cleaned = user_input.strip().lower()
    if cleaned in RULES:
        return RULES[cleaned]
    return "Sorry, I don't understand that yet. Type 'help' for a list of commands."


def save_chat():
    """Save conversation history to chat_log.txt."""
    global conversation_history, message_count
    try:
        with open(LOG_PATH, "w", encoding="utf-8") as f:
            f.write("=" * 50 + "\n")
            f.write("  Chat Log - Rule-Based Python Chatbot\n")
            f.write("  Session: {}\n".format(
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))
            f.write("=" * 50 + "\n\n")
            for role, text in conversation_history:
                f.write("{}: {}\n".format(role, text))
                if role == "Bot":
                    f.write("\n")
            f.write("-" * 50 + "\n")
            f.write("Total user messages: {}\n".format(message_count))
            f.write("-" * 50 + "\n")
    except IOError as e:
        print("Could not save chat log: {}".format(e))


# ──────────────────────────────────────────────
# HTML Page (embedded to keep it single-file)
# ──────────────────────────────────────────────

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Rule-Based Python Chatbot</title>
<meta name="description" content="An interactive rule-based chatbot built with Python. Chat in real-time through your browser.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
  /* ── Reset ── */
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --bg-body:       #f0ebe3;
    --bg-sidebar:    linear-gradient(160deg, #0d9373, #07745c, #064e3f);
    --bg-chat:       #fffdf9;
    --bg-input:      #f5f0e8;
    --accent:        #0d9373;
    --accent-light:  #14b892;
    --accent-pale:   rgba(13,147,115,0.10);
    --user-bubble:   linear-gradient(135deg, #0d9373, #07745c);
    --bot-bubble:    #f0ebe3;
    --text-dark:     #1a1a2e;
    --text-body:     #3d3d56;
    --text-light:    #7a7a8e;
    --text-white:    #fffdf9;
    --border:        rgba(13,147,115,0.12);
    --shadow-soft:   0 8px 40px rgba(0,0,0,0.08);
    --shadow-accent: 0 4px 20px rgba(13,147,115,0.25);
    --radius:        16px;
    --radius-sm:     10px;
    --transition:    0.3s cubic-bezier(.4,0,.2,1);
    --font:          'Outfit', -apple-system, BlinkMacSystemFont, sans-serif;
  }

  html, body { height: 100%; }

  body {
    font-family: var(--font);
    background: var(--bg-body);
    color: var(--text-dark);
    display: flex;
    justify-content: center;
    align-items: center;
    overflow: hidden;
    position: relative;
  }

  /* ── Mesh gradient background ── */
  body::before {
    content: '';
    position: fixed; inset: 0;
    background:
      radial-gradient(ellipse at 10% 20%, rgba(13,147,115,0.12) 0%, transparent 50%),
      radial-gradient(ellipse at 90% 80%, rgba(255,183,77,0.08) 0%, transparent 50%),
      radial-gradient(ellipse at 50% 50%, rgba(13,147,115,0.04) 0%, transparent 70%);
    pointer-events: none;
  }

  /* ── Main Layout: Sidebar + Chat ── */
  .app {
    position: relative; z-index: 1;
    display: flex;
    width: 94vw;
    max-width: 960px;
    height: 92vh;
    border-radius: 24px;
    overflow: hidden;
    box-shadow: var(--shadow-soft), 0 0 0 1px rgba(0,0,0,0.04);
    animation: scaleIn 0.5s ease-out;
  }

  @keyframes scaleIn {
    from { opacity: 0; transform: scale(0.96) translateY(16px); }
    to   { opacity: 1; transform: scale(1) translateY(0); }
  }

  /* ── Sidebar ── */
  .sidebar {
    width: 280px;
    background: var(--bg-sidebar);
    color: var(--text-white);
    padding: 32px 24px;
    display: flex;
    flex-direction: column;
    flex-shrink: 0;
    position: relative;
    overflow: hidden;
  }

  /* decorative circles */
  .sidebar::before {
    content: '';
    position: absolute;
    width: 200px; height: 200px;
    background: rgba(255,255,255,0.05);
    border-radius: 50%;
    top: -60px; right: -80px;
  }
  .sidebar::after {
    content: '';
    position: absolute;
    width: 140px; height: 140px;
    background: rgba(255,255,255,0.04);
    border-radius: 50%;
    bottom: 40px; left: -50px;
  }

  .sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 36px;
    position: relative;
    z-index: 1;
  }

  .sidebar-logo {
    width: 48px; height: 48px;
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(10px);
    border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 24px;
  }

  .sidebar-brand h2 {
    font-size: 18px;
    font-weight: 600;
    letter-spacing: -0.3px;
    line-height: 1.2;
  }

  .sidebar-brand small {
    font-size: 11px;
    font-weight: 300;
    opacity: 0.7;
  }

  .sidebar-label {
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    opacity: 0.5;
    margin-bottom: 14px;
    position: relative;
    z-index: 1;
  }

  .sidebar-commands {
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 4px;
    flex: 1;
    position: relative;
    z-index: 1;
    overflow-y: auto;
  }

  .sidebar-commands li {
    padding: 10px 14px;
    border-radius: var(--radius-sm);
    font-size: 13px;
    font-weight: 400;
    cursor: pointer;
    transition: var(--transition);
    display: flex;
    align-items: center;
    gap: 10px;
    opacity: 0.85;
  }

  .sidebar-commands li:hover {
    background: rgba(255,255,255,0.12);
    opacity: 1;
    transform: translateX(4px);
  }

  .sidebar-commands li .cmd-icon {
    width: 28px; height: 28px;
    background: rgba(255,255,255,0.1);
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 13px;
    flex-shrink: 0;
  }

  .sidebar-stats {
    margin-top: auto;
    padding-top: 20px;
    border-top: 1px solid rgba(255,255,255,0.1);
    position: relative;
    z-index: 1;
  }

  .sidebar-stats .stat-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 13px;
    padding: 6px 0;
    opacity: 0.8;
  }

  .sidebar-stats .stat-val {
    font-weight: 600;
    font-size: 15px;
    opacity: 1;
  }

  /* ── Chat Panel ── */
  .chat-panel {
    flex: 1;
    display: flex;
    flex-direction: column;
    background: var(--bg-chat);
    min-width: 0;
  }

  /* ── Chat Header ── */
  .chat-header {
    padding: 18px 24px;
    display: flex;
    align-items: center;
    gap: 12px;
    border-bottom: 1px solid var(--border);
    flex-shrink: 0;
    background: rgba(255,253,249,0.85);
    backdrop-filter: blur(12px);
  }

  .chat-avatar {
    width: 40px; height: 40px;
    border-radius: 50%;
    background: var(--user-bubble);
    display: flex; align-items: center; justify-content: center;
    font-size: 18px;
    color: #fff;
    box-shadow: var(--shadow-accent);
  }

  .chat-header-info h1 {
    font-size: 15px;
    font-weight: 600;
    color: var(--text-dark);
  }

  .chat-header-info .online {
    font-size: 12px;
    color: var(--accent);
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 5px;
  }

  .online-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: var(--accent-light);
    animation: liveDot 2s ease-in-out infinite;
  }

  @keyframes liveDot {
    0%, 100% { opacity: 1; transform: scale(1); }
    50%      { opacity: 0.5; transform: scale(0.75); }
  }

  /* ── Messages ── */
  .messages {
    flex: 1;
    overflow-y: auto;
    padding: 24px 24px 12px;
    display: flex;
    flex-direction: column;
    gap: 14px;
    scroll-behavior: smooth;
  }

  .messages::-webkit-scrollbar { width: 5px; }
  .messages::-webkit-scrollbar-track { background: transparent; }
  .messages::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.08); border-radius: 10px; }

  /* ── Bubbles ── */
  .msg {
    max-width: 78%;
    padding: 13px 18px;
    font-size: 14px;
    line-height: 1.6;
    animation: bubbleIn 0.35s ease-out;
    word-wrap: break-word;
    position: relative;
  }

  @keyframes bubbleIn {
    from { opacity: 0; transform: translateY(12px) scale(0.95); }
    to   { opacity: 1; transform: translateY(0) scale(1); }
  }

  .msg.bot {
    align-self: flex-start;
    background: var(--bot-bubble);
    color: var(--text-body);
    border-radius: 4px 18px 18px 18px;
  }

  .msg.user {
    align-self: flex-end;
    background: var(--user-bubble);
    color: #fff;
    border-radius: 18px 18px 4px 18px;
    box-shadow: var(--shadow-accent);
  }

  .msg .time {
    display: block;
    margin-top: 6px;
    font-size: 10px;
    opacity: 0.45;
    text-align: right;
    font-weight: 300;
  }

  /* ── Typing indicator ── */
  .typing {
    display: flex;
    gap: 5px;
    padding: 16px 20px;
    align-self: flex-start;
    background: var(--bot-bubble);
    border-radius: 4px 18px 18px 18px;
  }
  .typing span {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: var(--accent);
    opacity: 0.5;
    animation: bounce 1.4s ease-in-out infinite;
  }
  .typing span:nth-child(2) { animation-delay: 0.15s; }
  .typing span:nth-child(3) { animation-delay: 0.3s; }

  @keyframes bounce {
    0%, 80%, 100% { transform: translateY(0); opacity: 0.4; }
    40%           { transform: translateY(-6px); opacity: 1; }
  }

  /* ── Quick Chips ── */
  .chips {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    padding: 6px 24px 12px;
    flex-shrink: 0;
  }

  .chip {
    background: var(--bg-input);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 7px 16px;
    font-size: 12px;
    font-family: var(--font);
    font-weight: 500;
    color: var(--text-body);
    cursor: pointer;
    transition: var(--transition);
    white-space: nowrap;
  }

  .chip:hover {
    background: var(--accent);
    color: #fff;
    border-color: var(--accent);
    transform: translateY(-2px);
    box-shadow: var(--shadow-accent);
  }

  /* ── Input Bar ── */
  .input-bar {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 16px 24px;
    border-top: 1px solid var(--border);
    flex-shrink: 0;
    background: rgba(255,253,249,0.85);
    backdrop-filter: blur(12px);
  }

  #userInput {
    flex: 1;
    background: var(--bg-input);
    border: 1.5px solid transparent;
    border-radius: 14px;
    padding: 13px 18px;
    font-size: 14px;
    font-family: var(--font);
    color: var(--text-dark);
    outline: none;
    transition: var(--transition);
  }

  #userInput::placeholder { color: var(--text-light); }
  #userInput:focus {
    border-color: var(--accent);
    background: #fff;
    box-shadow: 0 0 0 4px var(--accent-pale);
  }

  #sendBtn {
    width: 48px; height: 48px;
    border: none;
    border-radius: 14px;
    background: var(--user-bubble);
    color: #fff;
    font-size: 18px;
    cursor: pointer;
    display: flex; align-items: center; justify-content: center;
    transition: var(--transition);
    flex-shrink: 0;
    box-shadow: var(--shadow-accent);
  }

  #sendBtn:hover {
    transform: scale(1.06);
    box-shadow: 0 6px 28px rgba(13,147,115,0.35);
  }

  #sendBtn:active { transform: scale(0.94); }

  /* send arrow SVG */
  #sendBtn svg {
    width: 20px; height: 20px;
    fill: none;
    stroke: #fff;
    stroke-width: 2;
    stroke-linecap: round;
    stroke-linejoin: round;
  }

  /* ── Exit banner ── */
  .exit-banner {
    padding: 18px;
    text-align: center;
    background: var(--accent-pale);
    border-top: 1px solid var(--border);
    animation: bubbleIn 0.4s ease-out;
  }

  .exit-banner p {
    font-size: 13px;
    color: var(--text-body);
    margin-bottom: 3px;
  }

  .exit-banner strong { color: var(--accent); }

  /* ── Responsive ── */
  @media (max-width: 760px) {
    .sidebar { display: none; }
    .app {
      max-width: 100%;
      width: 100vw;
      height: 100vh;
      border-radius: 0;
    }
  }
</style>
</head>

<body>

<div class="app">

  <!-- ── Sidebar ── -->
  <aside class="sidebar">
    <div class="sidebar-brand">
      <div class="sidebar-logo">&#x1F916;</div>
      <div>
        <h2>PyChat</h2>
        <small>Rule-Based Chatbot</small>
      </div>
    </div>

    <div class="sidebar-label">Available Commands</div>
    <ul class="sidebar-commands" id="sidebarCmds">
      <li onclick="sidebarSend('hello')"><span class="cmd-icon">&#x1F44B;</span> hello / hi / hey</li>
      <li onclick="sidebarSend('how are you')"><span class="cmd-icon">&#x1F60A;</span> how are you</li>
      <li onclick="sidebarSend('what is your name')"><span class="cmd-icon">&#x1F4DB;</span> what is your name</li>
      <li onclick="sidebarSend('who created you')"><span class="cmd-icon">&#x1F468;&#x200D;&#x1F4BB;</span> who created you</li>
      <li onclick="sidebarSend('what can you do')"><span class="cmd-icon">&#x2699;&#xFE0F;</span> what can you do</li>
      <li onclick="sidebarSend('help')"><span class="cmd-icon">&#x2753;</span> help</li>
      <li onclick="sidebarSend('thank you')"><span class="cmd-icon">&#x1F64F;</span> thank you</li>
      <li onclick="sidebarSend('bye')"><span class="cmd-icon">&#x1F44B;</span> bye / exit</li>
    </ul>

    <div class="sidebar-stats">
      <div class="stat-row">
        <span>Messages</span>
        <span class="stat-val" id="sidebarCount">0</span>
      </div>
      <div class="stat-row">
        <span>Status</span>
        <span class="stat-val" id="sidebarStatus" style="color:#4ade80">Active</span>
      </div>
    </div>
  </aside>

  <!-- ── Chat Panel ── -->
  <div class="chat-panel">

    <!-- Header -->
    <div class="chat-header">
      <div class="chat-avatar">&#x1F916;</div>
      <div class="chat-header-info">
        <h1>Python Chatbot</h1>
        <div class="online"><span class="online-dot"></span> Online &mdash; ready to chat</div>
      </div>
    </div>

    <!-- Messages -->
    <div class="messages" id="messages"></div>

    <!-- Quick-reply chips -->
    <div class="chips" id="chips">
      <button class="chip" onclick="sendChip(this)">hello</button>
      <button class="chip" onclick="sendChip(this)">how are you</button>
      <button class="chip" onclick="sendChip(this)">what is your name</button>
      <button class="chip" onclick="sendChip(this)">what can you do</button>
      <button class="chip" onclick="sendChip(this)">help</button>
      <button class="chip" onclick="sendChip(this)">thank you</button>
      <button class="chip" onclick="sendChip(this)">bye</button>
    </div>

    <!-- Input -->
    <div class="input-bar" id="inputBar">
      <input type="text" id="userInput" placeholder="Type your message..." autocomplete="off">
      <button id="sendBtn" title="Send">
        <svg viewBox="0 0 24 24"><path d="M22 2L11 13"/><path d="M22 2L15 22L11 13L2 9L22 2Z"/></svg>
      </button>
    </div>

  </div>
</div>

<script>
  const messagesEl  = document.getElementById('messages');
  const inputEl     = document.getElementById('userInput');
  const sendBtn     = document.getElementById('sendBtn');
  const chipsEl     = document.getElementById('chips');
  const inputBar    = document.getElementById('inputBar');
  const sideCount   = document.getElementById('sidebarCount');
  const sideStatus  = document.getElementById('sidebarStatus');
  let msgCount = 0;
  let ended = false;

  /* ── Helpers ── */
  function timeNow() {
    return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  }

  function scrollBottom() {
    messagesEl.scrollTop = messagesEl.scrollHeight;
  }

  function addBubble(text, role) {
    const div = document.createElement('div');
    div.className = 'msg ' + role;
    div.innerHTML = text + '<span class="time">' + timeNow() + '</span>';
    messagesEl.appendChild(div);
    scrollBottom();
  }

  function showTyping() {
    const div = document.createElement('div');
    div.className = 'typing';
    div.id = 'typingIndicator';
    div.innerHTML = '<span></span><span></span><span></span>';
    messagesEl.appendChild(div);
    scrollBottom();
  }

  function removeTyping() {
    const el = document.getElementById('typingIndicator');
    if (el) el.remove();
  }

  /* ── Send message ── */
  async function send(text) {
    if (ended) return;
    text = text.trim();
    if (!text) return;

    msgCount++;
    sideCount.textContent = msgCount;
    addBubble(text, 'user');
    inputEl.value = '';
    inputEl.focus();

    showTyping();

    try {
      const res = await fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: text })
      });
      const data = await res.json();
      removeTyping();
      addBubble(data.response, 'bot');

      if (data.exit) {
        ended = true;
        chipsEl.style.display = 'none';
        sideStatus.textContent = 'Ended';
        sideStatus.style.color = '#e57373';
        inputBar.innerHTML =
          '<div class="exit-banner" style="width:100%">' +
          '<p>Chat ended &mdash; <strong>' + data.count + ' messages</strong> sent</p>' +
          '<p style="font-size:11px;margin-top:2px;opacity:0.6">Conversation saved to chat_log.txt</p>' +
          '</div>';
      }
    } catch (err) {
      removeTyping();
      addBubble('Connection error. Is the server running?', 'bot');
    }
  }

  function sendChip(btn) { send(btn.textContent); }
  function sidebarSend(text) { send(text); }

  sendBtn.addEventListener('click', () => send(inputEl.value));
  inputEl.addEventListener('keydown', e => {
    if (e.key === 'Enter') send(inputEl.value);
  });

  /* ── Welcome message ── */
  window.addEventListener('DOMContentLoaded', () => {
    addBubble("Welcome! I'm your Python chatbot. Pick a command from the sidebar or type anything below to get started.", 'bot');
    inputEl.focus();
  });
</script>

</body>
</html>
"""

# ──────────────────────────────────────────────
# HTTP Request Handler
# ──────────────────────────────────────────────

class ChatHandler(BaseHTTPRequestHandler):
    """Handle GET (serve page) and POST /chat (process messages)."""

    def do_GET(self):
        """Serve the chat UI for any GET request."""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_PAGE.encode("utf-8"))

    def do_POST(self):
        """Process a chat message sent via JSON POST to /chat."""
        global message_count, conversation_history

        if self.path != "/chat":
            self.send_response(404)
            self.end_headers()
            return

        # Read the request body
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)

        try:
            data = json.loads(body)
            user_msg = data.get("message", "").strip()
        except (json.JSONDecodeError, AttributeError):
            user_msg = ""

        if not user_msg:
            response_text = "It looks like you didn't type anything. Try again!"
            payload = json.dumps({"response": response_text, "exit": False})
        else:
            # Track the message
            message_count += 1
            conversation_history.append(("User", user_msg))

            response_text = get_response(user_msg)
            conversation_history.append(("Bot", response_text))

            is_exit = user_msg.strip().lower() in EXIT_COMMANDS

            if is_exit:
                save_chat()

            payload = json.dumps({
                "response": response_text,
                "exit": is_exit,
                "count": message_count,
            })

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(payload.encode("utf-8"))

    # Silence default console logs for cleaner output
    def log_message(self, fmt, *args):
        return


# ──────────────────────────────────────────────
# Entry Point
# ──────────────────────────────────────────────

def main():
    """Start the HTTP server and open the chat in the browser."""
    server = HTTPServer((HOST, PORT), ChatHandler)
    print("=" * 55)
    print("   Rule-Based Python Chatbot — Web Server")
    print("=" * 55)
    print()
    print("   Server running at:  http://{}:{}".format(HOST, PORT))
    print("   Press Ctrl+C to stop the server.")
    print()
    print("-" * 55)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
        server.server_close()


if __name__ == "__main__":
    main()
