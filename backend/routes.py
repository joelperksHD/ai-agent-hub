from flask import Blueprint, request, jsonify
from .models import db, Message, Setting
from .ai_router import ai_router
import os

api_bp = Blueprint('api', __name__)

@api_bp.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    selected_models = data.get('models', ['openai']) # List of models to query

    if not user_message:
        return jsonify({"error": "Message is required"}), 400

    # Save user message to DB
    new_user_msg = Message(role='user', content=user_message, ai_model='user')
    db.session.add(new_user_msg)
    db.session.commit()

    responses = {}
    for model in selected_models:
        # Fetch conversation history for context (last 5 messages)
        history = Message.query.filter(
            (Message.ai_model == model) | (Message.ai_model == 'user')
        ).order_by(Message.timestamp.desc()).limit(5).all()
        
        formatted_history = [{"role": m.role, "content": m.content} for m in reversed(history)]
        
        response = ai_router.get_response(model, formatted_history)
        
        if "content" in response:
            # Save assistant response to DB
            new_assistant_msg = Message(role='assistant', content=response['content'], ai_model=model)
            db.session.add(new_assistant_msg)
            db.session.commit()
            responses[model] = response['content']
        else:
            responses[model] = f"Error: {response.get('error')}"

    return jsonify(responses)

@api_bp.route('/history', methods=['GET'])
def get_history():
    messages = Message.query.order_by(Message.timestamp.asc()).all()
    return jsonify([{"role": m.role, "content": m.content, "model": m.ai_model, "time": m.timestamp} for m in messages])

@api_bp.route('/settings', methods=['GET', 'POST'])
def settings():
    if request.method == 'POST':
        data = request.json
        for key, value in data.items():
            setting = Setting.query.filter_by(key=key).first()
            if setting:
                setting.value = value
            else:
                new_setting = Setting(key=key, value=value)
                db.session.add(new_setting)
        db.session.commit()
        return jsonify({"status": "success"})
    
    settings = Setting.query.all()
    return jsonify({s.key: s.value for s in settings})

@api_bp.route('/status', methods=['GET'])
def status():
    # Placeholder for ProtonVPN and other status checks
    twilio_status = "Ready" if os.getenv("TWILIO_ACCOUNT_SID") else "Not Configured"
    return jsonify({
        "protonvpn": "Connected (Kelowna, BC)",
        "openai": "Active",
        "grok": "Stubbed",
        "gemini": "Stubbed",
        "claude": "Stubbed",
        "raspberry_pi": "Offline",
        "arduino": "Offline",
        "harley_obd2": "Disconnected",
        "twilio": twilio_status
    })

@api_bp.route('/sms', methods=['POST'])
def sms_webhook():
    from_number = request.form.get('From')
    body = request.form.get('Body')
    
    if not body:
        return "No message body", 400

    # Save user message to DB
    new_user_msg = Message(role='user', content=body, ai_model='sms')
    db.session.add(new_user_msg)
    db.session.commit()

    # Get response from default AI (OpenAI)
    # Fetch conversation history for context (last 5 messages)
    history = Message.query.filter(
        (Message.ai_model == 'openai') | (Message.ai_model == 'sms')
    ).order_by(Message.timestamp.desc()).limit(5).all()
    
    formatted_history = [{"role": m.role, "content": m.content} for m in reversed(history)]
    
    response = ai_router.get_response('openai', formatted_history)
    
    if "content" in response:
        ai_content = response['content']
        # Save assistant response to DB
        new_assistant_msg = Message(role='assistant', content=ai_content, ai_model='openai_sms')
        db.session.add(new_assistant_msg)
        db.session.commit()
        
        # Reply via SMS
        ai_router.send_sms(from_number, ai_content)
        return "OK", 200
    else:
        return "AI Error", 500
