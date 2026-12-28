from flask import Flask, send_from_directory, request, jsonify
from flask_cors import CORS
import os
import sqlite3, hashlib, time

app = Flask(__name__)
CORS(app)

def db():
    c = sqlite3.connect('sham.db')
    c.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, email TEXT UNIQUE, password TEXT, balance INTEGER DEFAULT 1450)')
    c.execute('CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, email TEXT, type TEXT, coin TEXT, amount INTEGER, time INTEGER)')
    c.execute('CREATE TABLE IF NOT EXISTS payments(id INTEGER PRIMARY KEY, email TEXT, method TEXT, account TEXT, amount INTEGER, status TEXT, time INTEGER)')
    c.commit()
    return c

def hash_pw(p):
    return hashlib.sha256(p.encode()).hexdigest()

@app.route('/')
def serve_index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('.', path)

@app.route('/api/register', methods=['POST'])
def register():
    d = request.json
    email = d.get('email','').strip()
    pw = d.get('password','')
    if not email or not pw:
        return jsonify({'ok': False, 'msg': 'الرجاء إدخال البريد الإلكتروني وكلمة المرور'})
    c = db()
    try:
        c.execute('INSERT INTO users(email,password,balance) VALUES(?,?,?)', (email, hash_pw(pw), 1450+300))
        c.commit()
        return jsonify({'ok': True, 'msg': 'تم إنشاء الحساب بنجاح، تمت إضافة 300 SYRS هدية التثبيت', 'balance': 1750})
    except:
        return jsonify({'ok': False, 'msg': 'هذا الحساب موجود مسبقا'})

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files2(path):
    return send_from_directory('.', path)

@app.route('/api/login', methods=['POST'])
def login():
    d = request.json
    email = d.get('email','').strip()
    pw = d.get('password','')
    if email == 'admin@sham.sy' and pw == 'admin123':
        return jsonify({'ok': True, 'admin': True, 'balance': 99998550})
    c = db()
    r = c.execute('SELECT balance FROM users WHERE email=? AND password=?', (email, hash_pw(pw))).fetchone()
    if not r:
        return jsonify({'ok': False, 'msg': 'البريد الإلكتروني أو كلمة المرور غير صحيحة'})
    return jsonify({'ok': True, 'balance': r[0]})

@app.route('/')
def index2():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files3(path):
    return send_from_directory('.', path)

@app.route('/api/buy', methods=['POST'])
def buy():
    d = request.json
    email = d.get('email'); coin = d.get('coin')
    c = db()
    r = c.execute('SELECT balance FROM users WHERE email=?', (email,)).fetchone()
    if not r: return jsonify({'ok': False, 'msg': 'المستخدم غير موجود'})
    new = r[0] + 10
    c.execute('UPDATE users SET balance=? WHERE email=?', (new, email))
    c.execute('INSERT INTO orders(email,type,coin,amount,time) VALUES(?,?,?,?,?)', (email, 'شراء', coin, 10, int(time.time())))
    c.commit()
    return jsonify({'ok': True, 'balance': new, 'msg': f'تمت عملية الشراء بنجاح: +10 {coin}'})

@app.route('/')
def index3():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files4(path):
    return send_from_directory('.', path)

@app.route('/api/sell', methods=['POST'])
def sell():
    d = request.json
    email = d.get('email'); coin = d.get('coin')
    c = db()
    r = c.execute('SELECT balance FROM users WHERE email=?', (email,)).fetchone()
    if not r or r[0] < 10: return jsonify({'ok': False, 'msg': 'رصيدك الحالي غير كاف'})
    new = r[0] - 10
    c.execute('UPDATE users SET balance=? WHERE email=?', (new, email))
    c.execute('INSERT INTO orders(email,type,coin,amount,time) VALUES(?,?,?,?,?)', (email, 'بيع', coin, 10, int(time.time())))
    c.commit()
    return jsonify({'ok': True, 'balance': new, 'msg': f'تمت عملية البيع بنجاح: -10 {coin}'})

@app.route('/')
def index4():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files5(path):
    return send_from_directory('.', path)

@app.route('/api/payment', methods=['POST'])
def payment():
    d = request.json
    email = d.get('email'); method = d.get('method'); account = d.get('account'); amount = int(d.get('amount',0)); typ = d.get('typ')
    c = db()
    r = c.execute('SELECT balance FROM users WHERE email=?', (email,)).fetchone()
    if not r: return jsonify({'ok': False, 'msg': 'المستخدم غير موجود'})
    if typ == 'سحب' and amount > r[0]:
        return jsonify({'ok': False, 'msg': 'رصيدك الحالي غير كاف'})
    new = r[0] + amount if typ == 'ايداع' else r[0] - amount
    c.execute('UPDATE users SET balance=? WHERE email=?', (new, email))
    c.execute('INSERT INTO payments(email,method,account,amount,status,time) VALUES(?,?,?,?,?,?)', (email, method, account, amount, 'قيد المراجعة - بانتظار موافقة شام كاش', int(time.time())))
    c.commit()
    return jsonify({'ok': True, 'balance': new, 'msg': f'تم استلام طلب {typ} بقيمة {amount} SYRS عبر {method} - الحالة: قيد المراجعة'})

@app.route('/')
def index5():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files6(path):
    return send_from_directory('.', path)

@app.route('/api/balance/<email>')
def get_balance(email):
    c = db()
    r = c.execute('SELECT balance FROM users WHERE email=?', (email,)).fetchone()
    return jsonify({'balance': r[0] if r else 0})

if __name__ == '__main__':
    db()
    print('السيرفر الحقيقي يعمل على المنفذ 5000')
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))