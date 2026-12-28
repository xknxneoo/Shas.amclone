import pathlib
p = pathlib.Path("server.py")
t = p.read_text()
# rename our added one
t = t.replace("def index():\n    return send_from_directory('.', 'index.html')", "def serve_index():\n    return send_from_directory('.', 'index.html')", 1)
# if still duplicate, remove second serve_index block if original exists - keep only one
# ensure PORT fix still there
print("fixed2")
p.write_text(t)
