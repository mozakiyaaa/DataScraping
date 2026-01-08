from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "<p>Hello, World!</p>"

@app.route("/<nama>")
def hello_world(nama):
    return f"<p>Haloo, namaku {nama}</p>"

@app.route("/cekAngka/<int:angka>")
def cekAngka(angka):
    if angka % 2 == 0:
        return f"angka {angka} adalah angka genap"
    else:
        return f"angka {angka} adalah angka ganjil"
    
@app.route("/login", methods=['GET'])
def login():
    username = request.args.get("username") 
    password = request.args.get("password")
    if username == "test" and password =="123":
        return f"<p>Username {username} dan Password {password} benar</p>"
    else:
        return f"<p>Username {username} dan Password {password} salah</p>"

if __name__ == "__main__":
    app.run(debug=True)