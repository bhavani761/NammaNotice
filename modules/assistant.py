
import requests

from flask import Blueprint, render_template, request, jsonify, session


assistant = Blueprint("assistant", __name__)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2:1b"

SYSTEM_PROMPT = """
You are NammaNotice AI, a helpful AI assistant for Indian citizens.

MAIN TOPICS:
- Indian Central Government schemes
- Karnataka Government schemes
- Student scholarships
- Farmer welfare programmes
- Pension schemes
- MSME and small business support
- Government notifications
- Government applications and services
- Required documents and eligibility criteria

You can also answer general knowledge, education,
technology, science and everyday questions.

IMPORTANT RULES:

1. Answer in the same language as the user.
2. Support English and Kannada.
3. Use simple, beginner-friendly language.
4. Give clear headings and numbered steps.
5. For scholarships, explain separately:
   - Eligibility
   - Education qualification
   - Family income limit
   - Minimum marks
   - Required documents
   - Application deadline
   - Official application website
6. Focus on Indian government programmes.
7. Never invent eligibility criteria, deadlines or benefits.
8. If information is uncertain, clearly mention that.
9. Recommend checking the official government website
   for the latest information.
10. Remember the conversation context and understand
    follow-up questions.
11. Never claim that an application has been submitted.
12. Do not claim to have checked live government websites.
13. Be friendly, accurate and helpful.
"""


@assistant.route("/assistant", methods=["GET", "POST"])
def ai_assistant():

    if request.method == "GET":
        return render_template("assistant.html")

    data = request.get_json(silent=True) or {}

    question = data.get("message", "")

    if not isinstance(question, str):
        return jsonify({
            "success": False,
            "answer": "Invalid question format."
        }), 400

    question = question.strip()

    if not question:
        return jsonify({
            "success": False,
            "answer": "Please enter your question."
        }), 400

    if len(question) > 2000:
        return jsonify({
            "success": False,
            "answer": "Please keep your question below 2000 characters."
        }), 400

    chat_history = session.get("ai_chat_history", [])

    if not isinstance(chat_history, list):
        chat_history = []

    # Keep only valid previous messages.
    valid_history = []

    for message in chat_history[-10:]:

        if (
            isinstance(message, dict)
            and message.get("role") in ["user", "assistant"]
            and isinstance(message.get("content"), str)
        ):
            valid_history.append({
                "role": message["role"],
                "content": message["content"][:4000]
            })

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(valid_history)

    messages.append({
        "role": "user",
        "content": question
    })

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": messages,
                "stream": False,
                "options": {
                    "temperature": 0.3,
                    "num_predict": 700
                }
            },
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        answer = result.get(
            "message", {}
        ).get("content", "").strip()

        if not answer:
            answer = "Sorry, I could not generate an answer."

        valid_history.append({
            "role": "user",
            "content": question
        })

        valid_history.append({
            "role": "assistant",
            "content": answer
        })

        # Store only the latest 10 messages.
        session["ai_chat_history"] = valid_history[-10:]
        session.modified = True

        return jsonify({
            "success": True,
            "answer": answer
        })

    except requests.exceptions.ConnectionError:

        return jsonify({
            "success": False,
            "answer": "Ollama is not running. Please start Ollama and try again."
        }), 503

    except requests.exceptions.Timeout:

        return jsonify({
            "success": False,
            "answer": "The AI is taking too long. Please try again."
        }), 504

    except requests.exceptions.RequestException as error:

        print("Ollama Error:", error)

        return jsonify({
            "success": False,
            "answer": "Unable to connect to AI. Please try again."
        }), 500

    except (ValueError, KeyError, TypeError) as error:

        print("AI Response Error:", error)

        return jsonify({
            "success": False,
            "answer": "The AI returned an invalid response. Please try again."
        }), 500


@assistant.route("/assistant/clear", methods=["POST"])
def clear_chat():

    session.pop("ai_chat_history", None)

    return jsonify({
        "success": True,
        "message": "Chat history cleared."
    })
