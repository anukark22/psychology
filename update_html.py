import re

with open("code.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Add marked.js to head
html = html.replace("</script>\n<style>", "</script>\n<script src=\"https://cdn.jsdelivr.net/npm/marked/marked.min.js\"></script>\n<style>")

# 2. Modify main container to be the chat container and empty it
# We need to find the <main> and replace its inner <div>
main_start = html.find('<main class="relative h-screen w-full flex flex-col items-center pt-touch-target-min pb-24">')
main_end = html.find('</main>')

new_main = """<main class="relative h-screen w-full flex flex-col items-center pt-touch-target-min pb-24">
<div id="chat-container" class="w-full max-w-[720px] h-full flex flex-col px-margin-mobile md:px-margin-tablet overflow-y-auto pt-4 space-y-4">
</div>
</main>"""

html = html[:main_start] + new_main + html[main_end + len('</main>'):]

# 3. Add IDs to inputs and buttons
html = html.replace('<!-- Attachment Button -->\n<button class="w-11 h-11', '<!-- Attachment Button -->\n<button id="attach-btn" class="w-11 h-11')
html = html.replace('<input class="w-full', '<input id="chat-input" class="w-full')
html = html.replace('<!-- Send Button (Disabled State) -->\n<button class="w-11 h-11', '<!-- Send Button (Disabled State) -->\n<button id="send-btn" class="w-11 h-11')

# 4. Add file input
html = html.replace('<!-- Attachment Button -->', '<input type="file" id="file-input" class="hidden" accept="image/*">\n<!-- Attachment Button -->')

# 5. Add script tag at the end
script = """
<script>
    const chatContainer = document.getElementById('chat-container');
    const chatInput = document.getElementById('chat-input');
    const sendBtn = document.getElementById('send-btn');
    const attachBtn = document.getElementById('attach-btn');
    const fileInput = document.getElementById('file-input');
    
    let chatHistory = [];
    let selectedFile = null;

    // Empty send guard
    chatInput.addEventListener('input', () => {
        if (chatInput.value.trim() === '' && !selectedFile) {
            sendBtn.classList.add('bg-surface-container-high', 'text-on-surface-variant/40', 'cursor-not-allowed');
            sendBtn.classList.remove('bg-primary', 'text-on-primary', 'cursor-pointer');
        } else {
            sendBtn.classList.remove('bg-surface-container-high', 'text-on-surface-variant/40', 'cursor-not-allowed');
            sendBtn.classList.add('bg-primary', 'text-on-primary', 'cursor-pointer');
        }
    });

    attachBtn.addEventListener('click', () => {
        fileInput.click();
    });

    fileInput.addEventListener('change', () => {
        if (fileInput.files.length > 0) {
            selectedFile = fileInput.files[0];
            // Trigger input event to enable button
            chatInput.dispatchEvent(new Event('input'));
        }
    });

    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendBtn.click();
        }
    });

    function addMessage(text, isUser) {
        const bubble = document.createElement('div');
        if (isUser) {
            bubble.className = 'bg-primary-container text-on-primary-container rounded-3xl rounded-tr-sm p-4 max-w-[85%] self-end mb-4 font-body-md';
            bubble.textContent = text;
        } else {
            bubble.className = 'bg-surface-container-high text-on-surface rounded-3xl rounded-tl-sm p-4 max-w-[85%] self-start mb-4 font-body-md';
            bubble.innerHTML = marked.parse(text);
        }
        chatContainer.appendChild(bubble);
        chatContainer.scrollTop = chatContainer.scrollHeight;
        return bubble;
    }

    sendBtn.addEventListener('click', async () => {
        if (sendBtn.classList.contains('cursor-not-allowed')) return;

        const message = chatInput.value.trim();
        const file = selectedFile;
        
        chatInput.value = '';
        selectedFile = null;
        fileInput.value = '';
        chatInput.dispatchEvent(new Event('input'));

        let displayMessage = message;
        if (file) {
            displayMessage = "[Image uploaded] " + message;
        }
        
        addMessage(displayMessage, true);
        
        // Add typing indicator
        const typingBubble = document.createElement('div');
        typingBubble.className = 'bg-surface-container-high text-on-surface rounded-3xl rounded-tl-sm p-4 max-w-[85%] self-start mb-4 font-body-md flex gap-1 items-center';
        typingBubble.innerHTML = '<span class="w-2 h-2 bg-on-surface-variant rounded-full animate-bounce"></span><span class="w-2 h-2 bg-on-surface-variant rounded-full animate-bounce" style="animation-delay: 0.2s"></span><span class="w-2 h-2 bg-on-surface-variant rounded-full animate-bounce" style="animation-delay: 0.4s"></span>';
        chatContainer.appendChild(typingBubble);
        chatContainer.scrollTop = chatContainer.scrollHeight;

        try {
            let response;
            if (file) {
                const formData = new FormData();
                formData.append('file', file);
                formData.append('prompt', message);
                response = await fetch('/vision', {
                    method: 'POST',
                    body: formData
                });
            } else {
                response = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message, history: chatHistory })
                });
            }

            const data = await response.json();
            
            // Remove typing indicator
            chatContainer.removeChild(typingBubble);

            if (data.reply) {
                addMessage(data.reply, false);
                if (!file) {
                    chatHistory.push({ role: 'user', content: message });
                    chatHistory.push({ role: 'model', content: data.reply });
                }
            } else {
                addMessage("Something went wrong — please retry.", false);
            }
        } catch (error) {
            console.error(error);
            chatContainer.removeChild(typingBubble);
            addMessage("Something went wrong — please retry.", false);
        }
    });
</script>
</body>"""

html = html.replace("</body>", script)

with open("code.html", "w", encoding="utf-8") as f:
    f.write(html)
