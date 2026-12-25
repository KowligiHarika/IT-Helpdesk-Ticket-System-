from flask import Flask, request, render_template_string, redirect
import sqlite3
from pathlib import Path
app = Flask(__name__)
DB = Path(__file__).with_name('app.db')
STYLE = """<style>body{font:16px system-ui;background:#eef2f7;max-width:900px;margin:40px auto;padding:20px}main,article{background:white;padding:20px;border-radius:12px;margin:12px 0}input,textarea,select,button{font:inherit;padding:10px;margin:6px;max-width:90%}textarea{width:90%;height:110px}button{background:#2455a4;color:white;border:0;border-radius:6px}small{color:#555}</style>"""
STATUSES = ['Open', 'In progress', 'Resolved']
FIELDS = [('title', 'Issue'), ('owner', 'Assigned to'), ('priority', 'Priority')]
def init():
    with sqlite3.connect(DB) as con:
        con.execute("CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, title TEXT NOT NULL, owner TEXT NOT NULL, priority TEXT, status TEXT NOT NULL)")
@app.route('/',methods=['GET','POST'])
def home():
    init()
    with sqlite3.connect(DB) as con:
        if request.method=='POST':
            values=[request.form.get(k,'').strip() for k,label in FIELDS]
            if not all(values[:2]): return 'Required fields missing',400
            con.execute('INSERT INTO records(title,owner,priority,status) VALUES (?,?,?,?)',(*values,STATUSES[0]))
            return redirect('/')
        rows=con.execute('SELECT * FROM records ORDER BY id DESC').fetchall()
    counts={s:sum(r[4]==s for r in rows) for s in STATUSES}
    return render_template_string(STYLE+"""<h1>IT Helpdesk Ticket System</h1><main>{% for s,n in counts.items() %}<strong>{{s}}: {{n}}</strong> &nbsp; {% endfor %}</main><main><form method=post>{% for k,label in fields %}<label>{{label}} <input name={{k}} {% if k!='priority' %}required{% endif %}></label>{% endfor %}<button>Add record</button></form></main>{% for r in rows %}<article><strong>{{r[1]}}</strong><p>{{r[2]}} · {{r[3]}}</p><form method=post action='/update/{{r[0]}}'><select name=status>{% for s in statuses %}<option {% if s==r[4] %}selected{% endif %}>{{s}}</option>{% endfor %}</select><button>Update</button></form><form method=post action='/delete/{{r[0]}}'><button>Delete</button></form></article>{% endfor %}""",rows=rows,fields=FIELDS,statuses=STATUSES,counts=counts)
@app.post('/update/<int:record_id>')
def update(record_id):
    status=request.form.get('status')
    if status not in STATUSES: return 'Invalid status',400
    with sqlite3.connect(DB) as con: con.execute('UPDATE records SET status=? WHERE id=?',(status,record_id))
    return redirect('/')
@app.post('/delete/<int:record_id>')
def delete(record_id):
    with sqlite3.connect(DB) as con: con.execute('DELETE FROM records WHERE id=?',(record_id,))
    return redirect('/')

if __name__ == "__main__":
    app.run(port=5000)
