# Python Flask Chat Application

This is a simple real-time chat application built with Python, Flask, and Flask-SocketIO. It includes a user login system to differentiate between users in the chat.

## Features

-   Real-time messaging with WebSockets.
-   User authentication (login/logout).
-   Messages are broadcast to all connected users.
-   System messages for users joining or leaving the chat.

## Prerequisites

-   Python 3.6+
-   pip (Python package installer)

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/python-flask-chat-app.git
    cd python-flask-chat-app
    ```

2.  **Create and activate a virtual environment:**
    *   On macOS and Linux:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```
    *   On Windows:
        ```bash
        python -m venv venv
        venv\Scripts\activate
        ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  **Start the Flask application:**
    ```bash
    python app.py
    ```

2.  **Open your web browser** and navigate to `http://127.0.0.1:5000`.

3.  You will be redirected to the login page. You can log in with one of the following credentials:
    *   Username: `alice`, Password: `password1`
    *   Username: `bob`, Password: `password2`
    *   Username: `charlie`, Password: `password3`

4.  To test the chat functionality, open a second browser window (or an incognito window) and log in as a different user. Messages sent from one window will appear in real-time in the other.

## Project Structure

```
/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignore file
├── README.md               # This file
├── static/
│   ├── css/style.css       # Stylesheet
│   └── js/chat.js          # Client-side chat logic
└── templates/
    ├── base.html           # Base HTML template
    ├── login.html          # Login page
    └── chat.html           # Chat room page
```
