document.addEventListener('DOMContentLoaded', () => {
    // Connect to the WebSocket server
    const socket = io();

    const messagesDiv = document.getElementById('messages');
    const messageForm = document.getElementById('message-form');
    const messageInput = document.getElementById('message-input');

    // Function to add a message to the chat window
    function addMessage(data) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message');

        const userSpan = document.createElement('span');
        userSpan.classList.add('user');
        userSpan.textContent = data.user;

        const textSpan = document.createElement('span');
        textSpan.classList.add('text');
        textSpan.textContent = data.text;
        
        // Determine message type and apply styles
        if (data.user === 'System') {
            messageElement.classList.add('system');
            messageElement.appendChild(textSpan); // System messages don't need a user span
        } else {
            // A bit of a hack to know if the message is from the current user.
            // In a real app, the server would ideally send the user ID.
            // We can get the current username from the nav bar.
            const currentUsername = document.querySelector('nav .user-info strong').textContent;
            if (data.user === currentUsername) {
                messageElement.classList.add('mine');
            } else {
                messageElement.classList.add('other');
            }
            messageElement.appendChild(userSpan);
            messageElement.appendChild(textSpan);
        }

        messagesDiv.appendChild(messageElement);
        
        // Auto-scroll to the bottom
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
    }

    // Event listener for receiving messages from the server
    socket.on('message', (data) => {
        addMessage(data);
    });

    // Event listener for the message form submission
    messageForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const messageText = messageInput.value.trim();
        if (messageText) {
            // Send the message to the server
            socket.emit('message', { text: messageText });
            messageInput.value = '';
            messageInput.focus();
        }
    });

    // Notify when connected
    socket.on('connect', () => {
        console.log('Connected to the server.');
    });

    // Notify when disconnected
    socket.on('disconnect', () => {
        console.log('Disconnected from the server.');
        addMessage({ user: 'System', text: 'You have been disconnected.' });
    });
});
