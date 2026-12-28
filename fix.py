import pathlib
p = pathlib.Path("server.py")
t = p.read_text()
if "import os" not in t:
    t = t.replace("import sqlite3", "import os\nimport sqlite3")
if "send_from_directory" not in t:
    t = t.replace("from flask import Flask", "from flask import Flask, send_from_directory")
if "@app.route('/')" not in t:
    t = t.replace("@app.route('/api", "@app.route('/')\ndef index():\n    return send_from_directory('.', 'index.html')\n\n@app.route('/<path:path>')\ndef static_files(path):\n    return send_from_directory('.', path)\n\n@app.route('/api")
t = t.replace("port=5000", "port=int(os.environ.get('PORT', 5000))")
p.write_text(t)
print("fixed")
