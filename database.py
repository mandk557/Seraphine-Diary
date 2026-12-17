# this script creats database file (diary.db) using SQLite

import sqlite3

def init_db():
	conn = get_connection()
	cursor = conn.cursor()

	try:
		cursor.execute("""
			CREATE TABLE IF NOT EXISTS user_profile(
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				name TEXT,
				age INTEGER,
				fav_color TEXT,
				fav_food TEXT,
				hobby TEXT,
				theme TEXT
			)
		""")

		cursor.execute("""
			CREATE TABLE IF NOT EXISTS entries (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
				content TEXT,
				mood TEXT
			)
		""")

		conn.commit()

	finally:
		conn.close()

def profile_exists():
	conn = get_connection()
	cursor = conn.cursor()
	
	try:
		cursor.execute("SELECT COUNT(*) FROM user_profile")
		result = cursor.fetchone()[0]
		return result > 0

	except sqlite3.OperationalError:
		return False
	
	finally:
		conn.close()
	
def get_connection():
	conn = sqlite3.connect("diary.db")
	conn.row_factory = sqlite3.Row

	return conn

def create_profile(name, age, fav_color, fav_food, hobby, theme):
	conn = get_connection()
	cursor = conn.cursor()

	try:
		cursor.execute(
			"INSERT INTO user_profile (name, age, fav_color, fav_food, hobby, theme) VALUES (?, ?, ?, ?, ?, ?)",
			(name, age, fav_color, fav_food, hobby, theme)

		)

		conn.commit()

	finally:
		conn.close()

def get_profile():
	conn = get_connection()
	cursor = conn.cursor()

	try:
		cursor.execute("SELECT * FROM user_profile")
		profile = cursor.fetchone()
		return profile

	finally:
		conn.close()

def add_entry(content, mood):
	conn = get_connection()
	cursor = conn.cursor()
	
	try:
		cursor.execute(
				"INSERT INTO entries (content, mood) VALUES (?, ?)",
				(content, mood)
		)	
	
		conn.commit()

	finally:
		conn.close()

def get_entries():
	conn = get_connection()
	cursor = conn.cursor()

	try:
		cursor.execute("SELECT * FROM entries")
		entries = cursor.fetchall()
		return entries

	finally:
		conn.close()



