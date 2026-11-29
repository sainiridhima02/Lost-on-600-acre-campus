

from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__, template_folder="Templates", static_folder="Static")

items = [
    {
        "id": 1,
        "name": "Water Bottle",
        "status": "Found",
        "location": "Library",
        "date": "2026-10-13",
        "description": "Blue water bottle"
    },
    {
        "id": 2,
        "name": "Student ID Card",
        "status": "Lost",
        "location": "Cafeteria",
        "date": "2026-10-12",
        "description": "ID card lost near the cafeteria"
    },
    {
        "id": 3,
        "name": "Keys",
        "status": "Found",
        "location": "Classroom",
        "date": "2026-10-14",
        "description": "A set of keys was found"
    }
]

claims = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        item = {
            "id": max([i["id"] for i in items], default=0) + 1,
            "name": request.form["name"],
            "status": request.form["status"],
            "location": request.form["location"],
            "date": request.form["date"],
            "description": request.form["description"]
        }

        items.insert(0, item)
        return redirect(url_for("home"))

    return render_template("index.html", items=items)


@app.route("/claim/<int:item_id>", methods=["GET", "POST"])
def claim_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)

    if item is None or item["status"] != "Found":
        abort(404)

    if request.method == "POST":
        claim_id = max([c["id"] for c in claims], default=0) + 1

        claim = {
            "id": claim_id,
            "item_id": item_id,
            "item_name": item["name"],
            "name": request.form["name"],
            "contact":  request.form.get("contact", "Not provided"),
            "details": request.form["details"],
            "status": "Pending"
        }

        claims.append(claim)
        return redirect(url_for("claim_status", claim_id=claim_id))

    return render_template("claim.html", item=item)


@app.route("/claim-status/<int:claim_id>")
def claim_status(claim_id):
    claim = next((c for c in claims if c["id"] == claim_id), None)

    if claim is None:
        abort(404)

    return render_template("claim_status.html", claim=claim)


@app.route("/verify/<int:claim_id>", methods=["GET", "POST"])
def verify_claim(claim_id):
    claim = next((c for c in claims if c["id"] == claim_id), None)

    if claim is None:
        abort(404)

    if request.method == "POST":
        action = request.form.get("action")

        if action == "approve":
            claim["status"] = "Approved"
        elif action == "reject":
            claim["status"] = "Rejected"

        return redirect(url_for("claim_status", claim_id=claim_id))

    return render_template("verify.html", claim=claim)


if __name__ == "__main__":
    app.run(debug=True)
