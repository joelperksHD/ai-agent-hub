document.addEventListener('DOMContentLoaded', () => {
    const navItems = document.querySelectorAll('nav li');
    const sections = document.querySelectorAll('section');
    const chatContainer = document.getElementById('chat-container');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const settingsForm = document.getElementById('settings-form');
    const vpnStatus = document.getElementById('vpn-status');
    const twilioStatus = document.getElementById('twilio-status');

    // Navigation
    navItems.forEach(item => {
        item.addEventListener('click', () => {
            const target = item.getAttribute('data-target');
            navItems.forEach(i => i.classList.remove('active'));
            item.classList.add('active');
            sections.forEach(s => s.classList.remove('active'));
            document.getElementById(target).classList.add('active');
        });
    });

    // Chat functionality
    async function sendMessage() {
        const message = userInput.value.trim();
        if (!message) return;

        const selectedModels = Array.from(document.querySelectorAll('.model-selector input:checked'))
            .map(input => input.value);

        if (selectedModels.length === 0) {
            alert('Please select at least one AI model.');
            return;
        }

        appendMessage('user', message);
        userInput.value = '';

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message, models: selectedModels })
            });
            const data = await response.json();

            for (const [model, content] of Object.entries(data)) {
                appendMessage('ai', content, model);
            }
        } catch (error) {
            appendMessage('ai', 'Error connecting to the server.', 'system');
        }
    }

    function appendMessage(role, content, model = '') {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${role}`;
        
        let html = '';
        if (model) {
            html += `<span class="model-tag">${model}</span>`;
        }
        html += `<p>${content}</p>`;
        
        msgDiv.innerHTML = html;
        chatContainer.appendChild(msgDiv);
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    sendBtn.addEventListener('click', sendMessage);
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });

    // Settings functionality
    settingsForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(settingsForm);
        const data = Object.fromEntries(formData.entries());

        try {
            const response = await fetch('/api/settings', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            if (response.ok) {
                alert('Settings saved successfully!');
            }
        } catch (error) {
            alert('Error saving settings.');
        }
    });

    // Initial status check
    async function checkStatus() {
        try {
            const response = await fetch('/api/status');
            const data = await response.json();
            vpnStatus.textContent = data.protonvpn;
            
            if (twilioStatus) {
                twilioStatus.textContent = data.twilio;
                twilioStatus.className = data.twilio === 'Ready' ? 'status-online' : 'status-offline';
            }
        } catch (error) {
            vpnStatus.textContent = 'Unknown';
        }
    }

    // Load current settings
    async function loadSettings() {
        try {
            const response = await fetch('/api/settings');
            const data = await response.json();
            for (const [key, value] of Object.entries(data)) {
                const input = settingsForm.querySelector(`[name="${key}"]`);
                if (input) input.value = value;
            }
        } catch (error) {
            console.error('Error loading settings:', error);
        }
    }

    loadSettings();
    checkStatus();
    setInterval(checkStatus, 30000); // Check every 30 seconds
});
