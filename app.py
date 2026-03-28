from flask import Flask, request, render_template, send_file
from datetime import datetime
import csv

app = Flask(__name__)

# Save data
@app.route('/attendance', methods=['POST'])
def attendance():
    name = request.form.get('name', '')
    regno = request.form.get('regno', '')
    dept = request.form.get('dept', '')
    year = request.form.get('year', '')
    sec = request.form.get('sec', '')

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    data = f"{date},{time},{name},{regno},{dept},{year},{sec}\n"

    with open("attendance.txt", "a") as f:
        f.write(data)

    return "OK"


# Home page
@app.route('/')
def home():
    records = []
    try:
        with open("attendance.txt", "r") as f:
            for line in f:
                records.append(line.strip().split(","))
    except:
        pass

    return render_template("index.html", records=records)


# 🔥 Clear data
@app.route('/clear')
def clear():
    open("attendance.txt", "w").close()
    return "Cleared"


# 🔥 Export CSV (Excel)
@app.route('/download')
def download():
    with open("attendance.txt", "r") as f:
        lines = f.readlines()

    with open("attendance.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date","Time","Name","RegNo","Dept","Year","Section"])

        for line in lines:
            writer.writerow(line.strip().split(","))

    return send_file("attendance.csv", as_attachment=True)


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)