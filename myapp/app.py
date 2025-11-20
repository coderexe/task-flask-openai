from flask import Blueprint, render_template, request, jsonify
from datetime import datetime
from .db import db_query, count_tokens
from .api_response import get_ai_response


main_bp = Blueprint("main", __name__)
history_bp = Blueprint("history", __name__)
api_bp = Blueprint("api", __name__)


@main_bp.route("/", methods=["GET", "POST"])
def index():
    input_text = ""
    output_text = ""
    token_count = 0

    if request.method == "POST":
        input_text = request.form.get("input_text", "")
        token_count = count_tokens(input_text)
        created_at = datetime.utcnow().isoformat()
        
        output_text = get_ai_response(input_text)

        db_query(
                "INSERT INTO inputs (input_text, output_text, token_count, created_at) VALUES (?, ?, ?, ?)",
                (input_text, output_text, token_count, created_at)
                )

    return render_template("index.html", input_text=input_text, output_text = output_text, token_count=token_count)

@history_bp.route("/history", methods=["GET"])
def history():
    rows = db_query("SELECT input_text, output_text, token_count, created_at FROM inputs", fetch=True) or []
    return render_template("history.html", rows=rows)

# -------------------------
# REST API endpoints
# -------------------------
@api_bp.route("/chat", methods=["POST"])
def api_chat():
    data = request.get_json() or {}
    print(data)
    input_text = data.get("input_text", "")
    token_count = count_tokens(input_text)
    created_at = datetime.utcnow().isoformat()

    output_text = get_ai_response(input_text)

    db_query(
        "INSERT INTO inputs (input_text, output_text, token_count, created_at) VALUES (?, ?, ?, ?)",
        (input_text, output_text, token_count, created_at)
    )


    return jsonify({
            "input_text": input_text,
            "output_text": output_text,
            "token_count": token_count,
            "created_at": created_at
        })


@api_bp.route("/history", methods=["GET"])
def api_history():
    rows = db_query("SELECT input_text, output_text, token_count, created_at FROM inputs", fetch=True) or [""]*4
    history_list = [
            {
                "input_text": r[0],
                "output_text": r[1],
                "token_count": r[2],
                "created_at": r[3]
                }
            for r in rows
            ]
    return jsonify(history_list)
