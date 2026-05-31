from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from pymongo import MongoClient
from datetime import datetime
import hashlib
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

client = MongoClient("mongodb://localhost:27017/")
db = client["agent_skills_course"]
quiz_collection = db["quiz_answers"]
users_collection = db["users"]

LESSON_NAMES = {
    "que-son": "¿Qué son los Skills?",
    "primer-skill": "Tu primer Skill",
    "configuracion": "Configuración avanzada",
    "vs-otros": "Skills vs otras features",
    "compartir": "Compartir Skills",
    "troubleshooting": "Troubleshooting",
}

QUIZ_QUESTIONS = {
    "que-son": [
        {
            "id": "q1",
            "question": "¿Dónde deben vivir los skills de proyecto?",
            "options": [
                "~/.claude/skills/",
                ".claude/skills/ dentro del repo",
                "Cualquier carpeta del proyecto",
                "En el CLAUDE.md"
            ],
            "correct": 1
        },
        {
            "id": "q2",
            "question": "¿Cuándo carga Claude un skill?",
            "options": [
                "Al inicio de cada conversación siempre",
                "Solo cuando lo invocas con /skill",
                "Cuando tu request coincide semánticamente con la descripción",
                "Solo en proyectos con CLAUDE.md"
            ],
            "correct": 2
        }
    ],
    "primer-skill": [
        {
            "id": "q1",
            "question": "¿Cuál es la prioridad correcta cuando hay conflicto de nombres?",
            "options": [
                "Project → Personal → Enterprise → Plugins",
                "Enterprise → Personal → Project → Plugins",
                "Personal → Project → Enterprise → Plugins",
                "Plugins → Project → Personal → Enterprise"
            ],
            "correct": 1
        },
        {
            "id": "q2",
            "question": "¿Qué debes hacer después de editar un SKILL.md?",
            "options": [
                "Nada, se recarga automáticamente",
                "Correr claude --reload",
                "Reiniciar Claude Code",
                "Borrar el caché del skill"
            ],
            "correct": 2
        }
    ],
    "configuracion": [
        {
            "id": "q1",
            "question": "¿Qué hace el campo allowed-tools en el frontmatter?",
            "options": [
                "Lista las herramientas recomendadas para el skill",
                "Restringe qué herramientas puede usar Claude cuando el skill está activo",
                "Instala herramientas externas necesarias",
                "Define el orden de ejecución de las herramientas"
            ],
            "correct": 1
        },
        {
            "id": "q2",
            "question": "¿Cuántas líneas máximo se recomienda para SKILL.md?",
            "options": ["100", "250", "500", "Sin límite"],
            "correct": 2
        }
    ],
    "vs-otros": [
        {
            "id": "q1",
            "question": "¿Qué herramienta usarías para ejecutar un linter automáticamente cada vez que Claude guarda un archivo?",
            "options": ["Skill", "CLAUDE.md", "Hook", "Subagent"],
            "correct": 2
        },
        {
            "id": "q2",
            "question": "¿Cuál es la diferencia clave entre un skill y un subagent?",
            "options": [
                "Los skills son más rápidos",
                "El skill agrega conocimiento al contexto actual; el subagent corre en contexto aislado",
                "Los subagents solo funcionan en proyectos enterprise",
                "No hay diferencia práctica"
            ],
            "correct": 1
        }
    ],
    "compartir": [
        {
            "id": "q1",
            "question": "¿Los subagents built-in (Explorer, Plan, Verify) pueden usar skills?",
            "options": [
                "Sí, heredan todos los skills automáticamente",
                "Sí, pero solo los de proyecto",
                "No, ningún built-in agent puede usar skills",
                "Solo si se listan en CLAUDE.md"
            ],
            "correct": 2
        },
        {
            "id": "q2",
            "question": "¿Qué método usarías para desplegar un skill obligatorio a toda la organización?",
            "options": [
                "Commit al repo del proyecto",
                "Plugin en marketplace",
                "Enterprise managed settings",
                "Personal skill compartido"
            ],
            "correct": 2
        }
    ],
    "troubleshooting": [
        {
            "id": "q1",
            "question": "Tu skill existe pero Claude no lo usa. ¿Cuál es la causa más probable?",
            "options": [
                "El archivo tiene errores de sintaxis YAML",
                "La descripción no coincide con cómo haces tus requests",
                "Falta reiniciar Claude Code",
                "El skill tiene demasiadas líneas"
            ],
            "correct": 1
        },
        {
            "id": "q2",
            "question": "¿Cuál es el nombre correcto para el archivo de un skill?",
            "options": ["skill.md", "Skill.md", "SKILL.md", "skills.md"],
            "correct": 2
        }
    ]
}


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def current_user():
    username = session.get("username")
    if not username:
        return None
    return users_collection.find_one({"username": username}, {"_id": 0, "password": 0})


@app.route("/")
def index():
    user = current_user()
    if not user:
        return redirect(url_for("login"))
    return render_template("index.html", quiz_questions=QUIZ_QUESTIONS, user=user)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        if not username or not password:
            return render_template("register.html", error="Completa todos los campos.")
        if users_collection.find_one({"username": username}):
            return render_template("register.html", error="Ese nombre de usuario ya existe.")
        users_collection.insert_one({
            "username": username,
            "password": hash_password(password),
            "created_at": datetime.utcnow()
        })
        session["username"] = username
        return redirect(url_for("index"))
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        user = users_collection.find_one({"username": username})
        if not user or user["password"] != hash_password(password):
            return render_template("login.html", error="Usuario o contraseña incorrectos.")
        session["username"] = username
        return redirect(url_for("index"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/scores")
def scores():
    user = current_user()
    if not user:
        return redirect(url_for("login"))

    all_users = list(users_collection.find({}, {"_id": 0, "password": 0}))
    leaderboard = []

    for u in all_users:
        user_scores = {}
        total_correct = 0
        total_questions = 0
        for lesson_id, lesson_name in LESSON_NAMES.items():
            record = quiz_collection.find_one(
                {"username": u["username"], "lesson_id": lesson_id},
                sort=[("timestamp", -1)]
            )
            if record:
                user_scores[lesson_id] = {
                    "name": lesson_name,
                    "correct": record["correct_count"],
                    "total": record["total"],
                    "pct": round(record["score"] * 100)
                }
                total_correct += record["correct_count"]
                total_questions += record["total"]
            else:
                user_scores[lesson_id] = {
                    "name": lesson_name,
                    "correct": None,
                    "total": None,
                    "pct": None
                }

        overall = round((total_correct / total_questions) * 100) if total_questions > 0 else None
        leaderboard.append({
            "username": u["username"],
            "scores": user_scores,
            "overall": overall,
            "completed": sum(1 for s in user_scores.values() if s["pct"] is not None)
        })

    leaderboard.sort(key=lambda x: (x["overall"] is None, -(x["overall"] or 0)))

    return render_template("scores.html", leaderboard=leaderboard,
                           lesson_names=LESSON_NAMES, user=user)


@app.route("/api/quiz", methods=["POST"])
def submit_quiz():
    user = current_user()
    if not user:
        return jsonify({"error": "No autenticado"}), 401

    data = request.get_json()
    lesson_id = data.get("lesson_id")
    answers = data.get("answers", {})

    if lesson_id not in QUIZ_QUESTIONS:
        return jsonify({"error": "Lección no encontrada"}), 404

    questions = QUIZ_QUESTIONS[lesson_id]
    results = []
    correct_count = 0

    for q in questions:
        user_answer = answers.get(q["id"])
        is_correct = user_answer == q["correct"]
        if is_correct:
            correct_count += 1
        results.append({
            "id": q["id"],
            "correct": is_correct,
            "correct_index": q["correct"]
        })

    score = correct_count / len(questions)

    quiz_collection.insert_one({
        "username": user["username"],
        "lesson_id": lesson_id,
        "answers": answers,
        "score": score,
        "correct_count": correct_count,
        "total": len(questions),
        "timestamp": datetime.utcnow()
    })

    return jsonify({
        "results": results,
        "correct_count": correct_count,
        "total": len(questions),
        "score": score
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
