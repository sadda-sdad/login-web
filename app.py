from flask import Flask, request, render_template_string
import hashlib, json, os

app = Flask(__name__)
FILE = "users.json"

def load_users():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_users(users):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

def hash_password(p):
    return hashlib.sha256(p.encode()).hexdigest()

HTML = """
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Login</title>
<style>
*{box-sizing:border-box}
body{
    margin:0;
    height:100vh;
    background: linear-gradient(160deg,#5f72ff,#9b23ea);
    display:flex;
    justify-content:center;
    align-items:center;
    font-family: system-ui, sans-serif;
}
.card{
    width:100%;
    max-width:380px;
    margin:16px;
    background:white;
    border-radius:24px;
    padding:28px 22px;
    box-shadow:0 20px 40px rgba(0,0,0,.25);
}
h2{text-align:center;margin-bottom:20px;font-size:26px}
input{
    width:100%;
    padding:14px;
    font-size:16px;
    margin:10px 0;
    border-radius:14px;
    border:1px solid #ddd;
}
button{
    width:100%;
    padding:14px;
    font-size:18px;
    border:none;
    border-radius:14px;
    background:#5f72ff;
    color:white;
    margin-top:10px;
}
.msg{text-align:center;margin-top:12px;font-size:14px;color:red}
.switch{text-align:center;margin-top:16px;font-size:15px}
a{color:#5f72ff;text-decoration:none;font-weight:600}
</style>
</head>
<body>
<div class="card">
<h2>{{ title }}</h2>

<form method="post">
<input name="username" placeholder="ชื่อผู้ใช้" required>
<input name="password" type="password" placeholder="รหัสผ่าน" required>
<button>{{ button }}</button>
</form>

<div class="msg">{{ msg }}</div>

<div class="switch">
{% if mode == "login" %}
<a href="/register">สมัครสมาชิก</a>
{% else %}
<a href="/">กลับไปล็อกอิน</a>
{% endif %}
</div>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def login():
    msg=""
    if request.method=="POST":
        u=request.form["username"]
        p=hash_password(request.form["password"])
        users=load_users()
        if u in users and users[u]==p:
            return f"<h1 style='color:white;text-align:center'>🎉 ยินดีต้อนรับ {u}</h1>"
        msg="❌ ชื่อผู้ใช้หรือรหัสผ่านผิด"
    return render_template_string(HTML,title="เข้าสู่ระบบ",button="Login",msg=msg,mode="login")

@app.route("/register", methods=["GET","POST"])
def register():
    msg=""
    if request.method=="POST":
        u=request.form["username"]
        p=hash_password(request.form["password"])
        users=load_users()
        if u in users:
            msg="❌ มีผู้ใช้นี้แล้ว"
        else:
            users[u]=p
            save_users(users)
            msg="✅ สมัครสำเร็จ"
    return render_template_string(HTML,title="สมัครสมาชิก",button="Register",msg=msg,mode="register")

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)
