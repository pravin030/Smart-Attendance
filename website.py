from flask import Flask, request, render_template_string
from datetime import datetime

app = Flask(__name__)

@app.route('/attendance', methods=['POST'])
def attendance():
    name = request.form['name']
    regno = request.form['regno']
    dept = request.form['dept']
    year = request.form['year']
    sec = request.form['sec']

    now = datetime.now()

    data = f"{now.date()},{now.strftime('%H:%M:%S')},{name},{regno},{dept},{year},{sec}\n"

    with open("attendance.txt", "a") as f:
        f.write(data)

    return "OK"


@app.route('/')
def home():
    rows = []
    try:
        with open("attendance.txt", "r") as f:
            for line in f:
                rows.append(line.strip().split(","))
    except:
        pass

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>RFID Attendance</title>
        <style>
            body {
                font-family: 'Segoe UI', sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                margin: 0;
                padding: 0;
                color: #fff;
            }

            h1 {
                text-align: center;
                padding: 20px;
                margin: 0;
                font-size: 32px;
                letter-spacing: 1px;
            }

            .container {
                width: 90%;
                margin: auto;
                background: #ffffff;
                border-radius: 12px;
                padding: 20px;
                box-shadow: 0 8px 20px rgba(0,0,0,0.2);
                color: #000;
            }

            table {
                width: 100%;
                border-collapse: collapse;
                margin-top: 10px;
            }

            th {
                background: #4CAF50;
                color: white;
                padding: 12px;
                text-transform: uppercase;
            }

            td {
                padding: 10px;
                text-align: center;
            }

            tr:nth-child(even) {
                background: #f2f2f2;
            }

            tr:hover {
                background: #ddd;
                transform: scale(1.01);
                transition: 0.2s;
            }

            footer {
                text-align: center;
                padding: 10px;
                font-size: 14px;
                opacity: 0.8;
            }
        </style>
    </head>
    <body>

        <h1>📡 RFID Attendance Dashboard</h1>

        <div class="container">
            <table>
                <tr>
                    <th>Date</th>
                    <th>Time</th>
                    <th>Name</th>
                    <th>Reg No</th>
                    <th>Dept</th>
                    <th>Year</th>
                    <th>Section</th>
                </tr>

                {% for row in rows %}
                <tr>
                    {% for col in row %}
                    <td>{{ col }}</td>
                    {% endfor %}
                </tr>
                {% endfor %}

            </table>
        </div>

        <footer>🔥 Smart RFID Attendance System</footer>

    </body>
    </html>
    """

    return render_template_string(html, rows=rows)


app.run(host='0.0.0.0', port=5000)