from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("room_expenses.db")

#Add member
@app.route('/add_member', methods=['POST'])
def add_member():
    name = request.form['name']
    conn = get_db()
    conn.execute("INSERT INTO members (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()
    return redirect('/')

#AddExpenses
@app.route('/add_expense', methods=['POST'])
def add_expense():
    member_id = request.form['member_id']
    item = request.form['item']
    amount = request.form['amount']
    date = request.form['date']

    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (member_id, item, amount, date) VALUES (?, ?, ?, ?)",
        (member_id, item, amount, date)
    )
    conn.commit()
    conn.close()

    return redirect('/')

totals = conn.execute("""
    SELECT members.name, SUM(expenses.amount)
    FROM expenses
    JOIN members ON expenses.member_id = members.id
    GROUP BY members.name
""").fetchall()

@app.route('/')
def index():
    conn = get_db()

    members = conn.execute("SELECT * FROM members").fetchall()

    expenses = conn.execute("""
        SELECT expenses.*, members.name 
        FROM expenses 
        JOIN members ON expenses.member_id = members.id
    """).fetchall()

    conn.close()

    return render_template('index.html', members=members, expenses=expenses)