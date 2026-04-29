from flask import Flask, request, render_template

app = Flask(__name__)

def analyze_skills(syllabus, market):
    syllabus_skills = set([s.strip().lower() for s in syllabus.split(",")])
    market_skills = set([m.strip().lower() for m in market.split(",")])

    matched = syllabus_skills & market_skills
    missing = market_skills - syllabus_skills

    score = (len(matched) / len(market_skills)) * 100 if market_skills else 0

    suggestions = ["Learn " + skill for skill in missing]

    return matched, missing, round(score, 2), suggestions

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        domain = request.form.get("domain", "General")
        syllabus = request.form["syllabus"]
        market = request.form["market"]

        matched, missing, score, suggestions = analyze_skills(syllabus, market)

        return render_template("index.html",
                               domain=domain,
                               syllabus=syllabus,
                               market=market,
                               matched=matched,
                               missing=missing,
                               score=score,
                               suggestions=suggestions)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)