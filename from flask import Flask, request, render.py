from flask import Flask, request, render_template_string, jsonify
from datetime import datetime
import winsound
import threading

app = Flask(__name__)

alerts = []

def play_alarm():
    for i in range(3):
        winsound.Beep(2000,700)

html = """

<!DOCTYPE html>
<html>

<head>

<title>ExamAid Control Room</title>

<style>

body{
font-family:Segoe UI;
background:#020617;
color:white;
text-align:center;
margin:0;
}

header{
background:#0f172a;
padding:20px;
font-size:28px;
color:#38bdf8;
}

.container{
width:90%;
margin:auto;
}

button{
padding:12px 25px;
margin:15px;
border:none;
background:#22c55e;
border-radius:8px;
font-size:16px;
cursor:pointer;
}

button:hover{
background:#16a34a;
}

.stats{
font-size:22px;
margin-top:15px;
}

table{
margin:auto;
width:100%;
border-collapse:collapse;
margin-top:25px;
background:#1e293b;
}

th,td{
padding:14px;
border-bottom:1px solid #334155;
}

th{
background:#020617;
color:#38bdf8;
}

.alert{
color:#f87171;
font-weight:bold;
}

.flash{
animation:flash 0.4s;
}

@keyframes flash{
0%{background:#7f1d1d;}
100%{background:#020617;}
}

#popup{
position:fixed;
top:30%;
left:50%;
transform:translate(-50%,-50%);
background:#7f1d1d;
padding:40px;
font-size:26px;
display:none;
border-radius:12px;
}

</style>

</head>

<body id="body">

<header>ExamAid Smart Invigilator Control Room</header>

<div class="container">

<div class="stats">
Total Alerts : <span id="count">0</span>
</div>

<button onclick="exportExcel()">Save Table as Excel</button>

<div id="popup"></div>

<table id="alertTable">

<tr>
<th>Room</th>
<th>Alert</th>
<th>Date</th>
<th>Time</th>
</tr>

</table>

</div>

<script>

let previousCount = 0

function flash(){

let body=document.getElementById("body")

let count=0

let interval=setInterval(()=>{

body.classList.add("flash")

setTimeout(()=>{body.classList.remove("flash")},200)

count++

if(count==3){clearInterval(interval)}

},500)

}

function popup(room,alert){

let p=document.getElementById("popup")

p.innerHTML="⚠ ALERT<br>"+room+"<br>"+alert

p.style.display="block"

setTimeout(()=>{p.style.display="none"},3000)

}

function updateTable(data){

let table=document.getElementById("alertTable")

let rows=`<tr>
<th>Room</th>
<th>Alert</th>
<th>Date</th>
<th>Time</th>
</tr>`

data.forEach(a=>{

rows+=`
<tr>
<td>${a.room}</td>
<td class="alert">${a.alert}</td>
<td>${a.date}</td>
<td>${a.time}</td>
</tr>`

})

table.innerHTML=rows

document.getElementById("count").innerText=data.length

}

function fetchAlerts(){

fetch('/alerts')
.then(res=>res.json())
.then(data=>{

updateTable(data)

if(data.length>previousCount){

let last=data[data.length-1]

flash()

popup(last.room,last.alert)

}

previousCount=data.length

})

}

setInterval(fetchAlerts,1000)

function exportExcel(){

let table=document.getElementById("alertTable")

let html=table.outerHTML

let url='data:application/vnd.ms-excel,'+encodeURIComponent(html)

let link=document.createElement("a")

link.href=url
link.download="ExamAid_Alerts.xls"

link.click()

}

</script>

</body>

</html>

"""

@app.route('/')
def home():
    return render_template_string(html)

@app.route('/update', methods=['POST'])
def update():

    room=request.form['room']
    alert=request.form['alert']

    now=datetime.now()

    alerts.append({
        "room":room,
        "alert":alert,
        "date":now.strftime("%d-%m-%Y"),
        "time":now.strftime("%H:%M:%S")
    })

    threading.Thread(target=play_alarm).start()

    return "OK"

@app.route('/alerts')
def get_alerts():
    return jsonify(alerts)

app.run(host="0.0.0.0", port=5000)