from datetime import datetime, date
from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///devvault.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Snippet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    language = db.Column(db.String(40), nullable=False, default="Plain text")
    code = db.Column(db.Text, nullable=False)
    tags = db.Column(db.String(250), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Goal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(140), nullable=False)
    target = db.Column(db.Integer, nullable=False, default=7)
    completed = db.Column(db.Integer, nullable=False, default=0)

class Resource(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(140), nullable=False)
    url = db.Column(db.String(500), nullable=False)
    category = db.Column(db.String(60), default="General")

class CodingDay(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.String(10), unique=True, nullable=False)
    minutes = db.Column(db.Integer, default=0)

with app.app_context():
    db.create_all()
    if Goal.query.count() == 0:
        db.session.add_all([
            Goal(title="Solve 5 DSA problems", target=5, completed=2),
            Goal(title="Build a mini project", target=1, completed=0),
            Goal(title="Read technical documentation", target=4, completed=1),
        ])
    if Resource.query.count() == 0:
        db.session.add_all([
            Resource(title="MDN Web Docs", url="https://developer.mozilla.org/", category="Documentation"),
            Resource(title="Python Documentation", url="https://docs.python.org/3/", category="Documentation"),
            Resource(title="Flask Documentation", url="https://flask.palletsprojects.com/", category="Framework"),
        ])
    db.session.commit()

@app.route("/")
def index():
    return render_template("index.html")

@app.get("/api/dashboard")
def dashboard():
    today = date.today().isoformat()
    days = []
    from datetime import timedelta
    for offset in range(6, -1, -1):
        d = (date.today() - timedelta(days=offset)).isoformat()
        record = CodingDay.query.filter_by(day=d).first()
        days.append({"day": d, "minutes": record.minutes if record else 0})
    return jsonify({
        "snippets": Snippet.query.count(),
        "goals": Goal.query.count(),
        "resources": Resource.query.count(),
        "minutes_week": sum(x["minutes"] for x in days),
        "days": days,
        "goals_list": [{"id":g.id,"title":g.title,"target":g.target,"completed":g.completed} for g in Goal.query.order_by(Goal.id.desc()).all()]
    })

@app.route("/api/snippets", methods=["GET", "POST"])
def snippets():
    if request.method == "GET":
        q = request.args.get("q", "").strip().lower()
        language = request.args.get("language", "").strip()
        items = Snippet.query.order_by(Snippet.created_at.desc()).all()
        result = []
        for s in items:
            if q and q not in (s.title + " " + s.code + " " + s.tags).lower():
                continue
            if language and s.language != language:
                continue
            result.append({"id":s.id,"title":s.title,"language":s.language,"code":s.code,"tags":s.tags,"created_at":s.created_at.strftime("%d %b %Y")})
        return jsonify(result)
    data = request.get_json() or {}
    if not data.get("title", "").strip() or not data.get("code", "").strip():
        return jsonify({"error":"Title and code are required."}), 400
    item = Snippet(title=data["title"].strip(), language=data.get("language","Plain text"), code=data["code"], tags=data.get("tags","").strip())
    db.session.add(item); db.session.commit()
    return jsonify({"message":"Snippet saved.","id":item.id}), 201

@app.delete("/api/snippets/<int:item_id>")
def delete_snippet(item_id):
    item = db.session.get(Snippet, item_id)
    if not item: return jsonify({"error":"Snippet not found."}), 404
    db.session.delete(item); db.session.commit()
    return jsonify({"message":"Snippet deleted."})

@app.route("/api/goals", methods=["GET", "POST"])
def goals():
    if request.method == "GET":
        return jsonify([{"id":g.id,"title":g.title,"target":g.target,"completed":g.completed} for g in Goal.query.order_by(Goal.id.desc()).all()])
    data = request.get_json() or {}
    title = data.get("title","").strip()
    try: target = int(data.get("target", 1))
    except (TypeError, ValueError): target = 0
    if not title or target < 1 or target > 365:
        return jsonify({"error":"Enter a title and a target between 1 and 365."}), 400
    goal = Goal(title=title, target=target)
    db.session.add(goal); db.session.commit()
    return jsonify({"message":"Goal created.","id":goal.id}), 201

@app.post("/api/goals/<int:goal_id>/increment")
def increment_goal(goal_id):
    goal = db.session.get(Goal, goal_id)
    if not goal: return jsonify({"error":"Goal not found."}), 404
    goal.completed = min(goal.completed + 1, goal.target)
    db.session.commit()
    return jsonify({"completed":goal.completed,"target":goal.target})

@app.delete("/api/goals/<int:goal_id>")
def delete_goal(goal_id):
    goal = db.session.get(Goal, goal_id)
    if not goal: return jsonify({"error":"Goal not found."}), 404
    db.session.delete(goal); db.session.commit()
    return jsonify({"message":"Goal deleted."})

@app.route("/api/resources", methods=["GET", "POST"])
def resources():
    if request.method == "GET":
        return jsonify([{"id":r.id,"title":r.title,"url":r.url,"category":r.category} for r in Resource.query.order_by(Resource.id.desc()).all()])
    data = request.get_json() or {}
    title, url = data.get("title","").strip(), data.get("url","").strip()
    if not title or not url.startswith(("https://","http://")):
        return jsonify({"error":"Enter a title and a valid http(s) URL."}), 400
    item = Resource(title=title, url=url, category=data.get("category","General").strip() or "General")
    db.session.add(item); db.session.commit()
    return jsonify({"message":"Resource saved.","id":item.id}), 201

@app.delete("/api/resources/<int:item_id>")
def delete_resource(item_id):
    item = db.session.get(Resource, item_id)
    if not item: return jsonify({"error":"Resource not found."}), 404
    db.session.delete(item); db.session.commit()
    return jsonify({"message":"Resource deleted."})

@app.post("/api/coding-session")
def coding_session():
    data = request.get_json() or {}
    try: minutes = int(data.get("minutes", 0))
    except (TypeError, ValueError): minutes = 0
    if minutes < 1 or minutes > 1440:
        return jsonify({"error":"Minutes must be between 1 and 1440."}), 400
    today = date.today().isoformat()
    record = CodingDay.query.filter_by(day=today).first()
    if not record:
        record = CodingDay(day=today, minutes=0); db.session.add(record)
    record.minutes += minutes
    db.session.commit()
    return jsonify({"message":"Coding time logged.","minutes":record.minutes})

@app.get("/health")
def health():
    return jsonify({"status":"ok"})

if __name__ == "__main__":
    app.run(debug=True)
