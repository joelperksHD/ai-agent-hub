import os
from openai import OpenAI
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

class AIRouter:
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.twilio_client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))
        self.twilio_phone = os.getenv("TWILIO_PHONE_NUMBER")

    def get_response(self, model_name, messages):
        if model_name == "openai":
            return self._openai_response(messages)
        elif model_name == "grok":
            return self._stub_response("Grok")
        elif model_name == "gemini":
            return self._stub_response("Gemini")
        elif model_name == "claude":
            return self._stub_response("Claude")
        else:
            return {"error": "Model not supported"}

    def _openai_response(self, messages):
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=messages
            )
            return {"content": response.choices[0].message.content}
        except Exception as e:
            return {"error": str(e)}

    def _stub_response(self, name):
        return {"content": f"This is a stub response from {name}. Please add your API key to enable full functionality."}

    def send_sms(self, to_number, body):
        try:
            message = self.twilio_client.messages.create(
                body=body,
                from_=self.twilio_phone,
                to=to_number
            )
            return {"sid": message.sid}
        except Exception as e:
            return {"error": str(e)}

ai_router = AIRouter()
