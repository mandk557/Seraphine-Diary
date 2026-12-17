# this code is doing "Handles URLs, requests and routing"

from flask import Flask, render_template, request, redirect, url_for, jsonify

from database import init_db, profile_exists, create_profile, get_profile, get_entries, add_entry

app = Flask("Seraphine Diary")

app.secret_key = "seraphineisthegoddes"

init_db()

@app.route("/")
def home():
	exists = profile_exists()

	if not exists:
		return redirect(url_for("setup"))

	profile = get_profile()
	entries = get_entries()

	return render_template("diary.html", profile=profile, entries=entries)


@app.route("/setup", methods=["GET", "POST"])
def setup():

	if profile_exists():
		return redirect(url_for("home"))


	if request.method == "GET":
		return render_template("setup.html", form_data={})

	name = request.form.get("name", "").strip()
	age_raw = request.form.get("age", "").strip()
	fav_color = request.form.get("fav_color", "").strip()
	fav_food = request.form.get("fav_food", "").strip()
	hobby = request.form.get("hobby", "").strip()
	theme = request.form.get("theme", "").strip()

	if age_raw.isdigit():
		age = int(age_raw)
		if age < 1 or age > 100:
			return render_template(
				"setup.html",
			 	error="Age must be between 1 and 100",
			 	form_data = request.form
			 )

	else:
		return render_template(
			"setup.html",
		 	error="Invalid age",
		 	form_data = request.form
		)

	if not all([name, fav_color, fav_food, hobby, theme]):
		return render_template(
			"setup.html", 
			error="A field is empty",
			form_data = request.form
		)


	create_profile(name, age, fav_color, fav_food, hobby, theme)

	return redirect(url_for("home"))

@app.route("/add_entry", methods=["POST"])
def add_diary_entry():
	content = request.form.get("content", "").strip()
	mood = request.form.get("mood", "").strip()

	if not content:
		return redirect(url_for("home"))

	add_entry(content, mood)

	return redirect(url_for("home"))

@app.route("/mood-ai", methods=["GET"])
def mood_ai():
	if not profile_exists():
		return redirect(url_for("setup"))

	profile = get_profile()
	entries = get_entries()

	return render_template("mood-ai.html", profile=profile, entries=entries)

@app.route("/api/mood-ai", methods=["POST"])
def mood_ai_api():
	profile = get_profile()

	if not profile:
		return jsonify({"error": "Profile not found"}), 404

	data = request.get_json(silent=True) or {}
	message = data.get("message", "")

	if not isinstance(message, str):
		return jsonify({"error": "Message must be text"}), 400

	message = message.strip()

	if not message:
		return jsonify({"error": "Message cannot be empty"}), 400

	entries = get_entries()

	name = profile["name"]
	hobby = profile["hobby"]
	fav_food = profile["fav_food"]
	fav_color = profile["fav_color"]

	message_lower = message.lower()
	words = message_lower.split()

	happy_entries = []

	for entry in entries:
		mood = (entry["mood"] or "").lower()

		if mood in ["happy", "excited", "good", "great", "joyful"]:
			happy_entries.append(entry)

	if any(word in message_lower for word in ["sad", "depressed", "unhappy", "lonely", "bad"]):
		reply = (
				f"I'm sorry you're feeling this way, {name}. "
				"You don't have to hide your feelings from me. "
				"I'm here to listen, and you don't have to figure everything out right now."
		)

		if happy_entries:
			reply += (
				" Remember, you've also had some happier moments. "
				"We can revisit those memories whenever you'd like."
			)

	elif any(word in words for word in ["hello", "hi", "hey"]):
		reply = (
				f"Hey, {name}! ❤️ It's lovely to see you. "
				"How are you feeling today?"
		)

	elif any(word in message_lower for word in ["food", "eat", "hungry"]):
		reply = (
				f"I remember your favorite food is {fav_food}! "
				"Maybe thinking about something you enjoy could brighten your day."
		)

	elif any(word in message_lower for word in ["hobby", "programming", "interest"]):
		reply = (
				f"I remember that you enjoy {hobby}! "
				"Is that something you'd like to spend some time doing today?"
		)

	else:
		reply = (
				f"I'm listening, {name}. "
				"Tell me more about what's on your mind. "
				"You don't have to rush."
	)

	return jsonify({"reply": reply})

if __name__ == "__main__":
	app.run(debug=True)