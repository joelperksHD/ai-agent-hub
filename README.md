# Personal AI Agent Hub

This project is a personal AI agent hub web application, featuring a dark-themed dashboard, a Python Flask backend, and integration with various AI models. It currently has full integration with OpenAI and Twilio SMS, and includes stubs for Grok, Gemini, and Claude.

## Features

### Frontend (HTML/CSS/JavaScript)
- **Dark-themed Dashboard**: Clean and modern user interface.
- **Responsive Design**: Mobile-friendly layout.
- **Connected AIs**: Displays status and strengths of connected AI models.
- **Chat Interface**: Interact with selected AI models or all at once, with side-by-side responses.
- **API Key Management**: Panel to add/edit API keys for OpenAI, Grok, Gemini, Claude, and Twilio.
- **Placeholders**: Sections for IoT (Raspberry Pi, Arduino), Email, and Harley OBD2 integration.

### Backend (Python Flask)
- **AI Routing**: Routes messages to selected AI(s).
- **OpenAI Integration**: Fully functional chat with OpenAI using your API key.
- **Twilio SMS Integration**: Fully functional incoming and outgoing SMS routing.
- **Stub Endpoints**: Ready for Grok, Gemini, and Claude when their API keys are provided.
- **Conversation History**: Stores chat messages in an SQLite database.
- **`/settings` Endpoint**: Manages API keys and other configurations.
- **`/status` Endpoint**: Provides real-time status of connected services and devices.

## Setup Instructions

Follow these steps to set up and run the AI Agent Hub on your Linux or macOS system.

### 1. Clone the Repository

```bash
git clone <repository_url> # Replace with actual repository URL if applicable
cd ai_agent_hub
```

### 2. Set up Python Environment

It's recommended to use a virtual environment.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory of the project (`ai_agent_hub/.env`) and populate it with your API keys and other settings. An example `.env` file is provided below:

```
OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY
GROK_API_KEY=
GEMINI_API_KEY=
CLAUDE_API_KEY=
TWILIO_ACCOUNT_SID=ACa0ca739778
TWILIO_AUTH_TOKEN=44a9889995ca7
TWILIO_PHONE_NUMBER=+15187194146
USER_PHONE_NUMBER=+12503909316
DASHBOARD_PASSWORD=admin # Change this to a strong password
DATABASE_URL=sqlite:////home/ubuntu/ai_agent_hub/data/ai_hub.db
```

### 4. Run the Application

Navigate to the `ai_agent_hub` directory and run the Flask application:

```bash
cd ai_agent_hub
export PYTHONPATH=$PYTHONPATH:.
python3 -m backend.app
```

The application will start on `http://127.0.0.1:5000`.

### 5. Access the Dashboard

The application is deployed and accessible at the following live URL:
**[https://5000-ics1o0swm5kq1rqysiost-db4b4c56.us2.manus.app](https://5000-ics1o0swm5kq1rqysiost-db4b4c56.us2.manus.app)**

### 6. Configure Twilio SMS Webhook

To receive and reply to SMS messages, configure your Twilio phone number to point to the live deployment URL.

1. **Configure Twilio**:
   - Log in to your [Twilio Console](https://console.twilio.com/).
   - Navigate to **Phone Numbers** > **Manage** > **Active Numbers**.
   - Click on your Twilio phone number (`+15187194146`).
   - Scroll down to the **Messaging** section.
   - Under **A MESSAGE COMES IN**, select **Webhook** and paste the live deployment URL followed by `/api/sms`:
     `https://5000-ics1o0swm5kq1rqysiost-db4b4c56.us2.manus.app/api/sms`
   - Ensure the HTTP method is set to **HTTP POST**.
   - Click **Save**.

**Important Note for Trial Accounts**: If you are using a Twilio trial account, you MUST verify your destination phone number (`+12503909316`) in the Twilio Console before you can send SMS messages to it. Go to **Verified Caller IDs** in the console to add and verify your number.

## Project Structure

```
ai_agent_hub/
├── backend/
│   ├── __init__.py
│   ├── app.py          # Main Flask application
│   ├── models.py       # SQLAlchemy database models
│   ├── routes.py       # API endpoints
│   └── ai_router.py    # AI model routing logic
├── data/
│   └── ai_hub.db       # SQLite database (will be created on first run)
├── frontend/
│   ├── static/
│   │   ├── style.css   # Frontend styles
│   │   └── script.js   # Frontend JavaScript
│   └── templates/
│       └── index.html  # Main HTML dashboard
├── .env                # Environment variables (API keys, etc.)
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## License

This project is open-source and available under the MIT License.
