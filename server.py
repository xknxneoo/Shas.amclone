import os, random, sqlite3, smtplib, ssl
from email.message import EmailMessage
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import secrets

app = Flask(__name__)
CORS(app)
DB = "sham.db"

EMAIL_USER = os.environ.get("EMAIL_USER", "")
EMAIL_PASS = os.environ.get("EMAIL_PASS", "")

def db():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init():
    c = db()
    c.execute("""CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, phone TEXT UNIQUE, email TEXT UNIQUE,
        password TEXT, pin TEXT, balance REAL DEFAULT 300,
        email_verified INTEGER DEFAULT 0, created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    c.execute("""CREATE TABLE IF NOT EXISTS codes(
        email TEXT PRIMARY KEY, code TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS trades(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER, type TEXT, amount REAL, price REAL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    c.commit(); c.close()
init()

def send_email(to, code):
    if not EMAIL_USER or not EMAIL_PASS:
        print(f"CODE FOR {to}: {code}")
        return True
    try:
        msg = EmailMessage()
        msg["Subject"] = "كود تأكيد شام تداول"
        msg["From"] = EMAIL_USER
        msg["To"] = to
        msg.set_content(f"كود التأكيد تبعك: {code}\nلا تعطيه لحدا.")
        ctx = ssl.create_default_context()
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ctx) as s:
            s.login(EMAIL_USER, EMAIL_PASS)
            s.send_message(msg)
        return True
    except Exception as e:
        print(e)
        return False

@app.route("/")
def home():
    return jsonify({"status": "ok", "app": "Sham Trading Server"})

@app.route("/send-code", methods=["POST"])
def send_code():
    d = request.json or {}
    email = d.get("email", "").strip().lower()
    if not email: return jsonify({"error": "حط بريدك"}), 400
    code = str(random.randint(100000, 999999))
    c = db()
    c.execute("INSERT OR REPLACE INTO codes(email, code) VALUES(?,?)", (email, code))
    c.commit(); c.close()
    send_email(email, code)
    return jsonify({"ok": True, "msg": "تم إرسال الكود على بريدك"})

@app.route("/register", methods=["POST"])
def register():
    d = request.json or {}
    name, phone, email, password, pin, code = d.get("name",""), d.get("phone",""), d.get("email","").lower(), d.get("password",""), d.get("pin",""), d.get("code","")
    if not all([name, phone, email, password, pin, code]):
        return jsonify({"error": "عبي كل الحقول"}), 400
    c = db()
    row = c.execute("SELECT code FROM codes WHERE email=?", (email,)).fetchone()
    if not row or row["code"] != str(code):
        c.close(); return jsonify({"error": "كود البريد غلط"}), 400
    try:
        c.execute("INSERT INTO users(name,phone,email,password,pin,email_verified) VALUES(?,?,?,?,?,1)",
                  (name, phone, email, generate_password_hash(password), pin))
        c.commit()
        uid = c.execute("SELECT id FROM users WHERE email=?", (email,)).fetchone()["id"]
        c.close()
        return jsonify({"ok": True, "user_id": uid, "balance": 300})
    except:
        c.close(); return jsonify({"error": "الرقم أو البريد مسجل من قبل"}), 400

@app.route("/login", methods=["POST"])
def login():
    d = request.json or {}
    email, password = d.get("email","").lower(), d.get("password","")
    c = db()
    u = c.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
    c.close()
    if not u or not check_password_hash(u["password"], password):
        return jsonify({"error": "بريد أو كلمة سر غلط"}), 400
    token = secrets.token_hex(16)
    return jsonify({"ok": True, "user_id": u["id"], "name": u["name"], "balance": u["balance"], "token": token})

@app.route("/wallet/<int:uid>")
def wallet(uid):
    c = db()
    u = c.execute("SELECT name,balance FROM users WHERE id=?", (uid,)).fetchone()
    c.close()
    if not u: return jsonify({"error": "مستخدم غير موجود"}), 404
    return jsonify({"name": u["name"], "balance": u["balance"]})

@app.route("/trade", methods=["POST"])
def trade():
    d = request.json or {}
    uid, typ, amount = d.get("user_id"), d.get("type"), float(d.get("amount", 0))
    c = db()
    u = c.execute("SELECT balance FROM users WHERE id=?", (uid,)).fetchone()
    if not u: c.close(); return jsonify({"error": "سجل دخول أولاً"}), 400
    bal = u["balance"]
    if typ == "buy":
        if bal < amount: c.close(); return jsonify({"error": "رصيدك ما بيكفي"}), 400
        bal -= amount
    else:
        bal += amount
    c.execute("UPDATE users SET balance=? WHERE id=?", (bal, uid))
    c.execute("INSERT INTO trades(user_id,type,amount,price) VALUES(?,?,?,?)", (uid, typ, amount, 1.0))
    c.commit(); c.close()
    return jsonify({"ok": True, "balance": bal})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
