from flask import Flask

app = Flask(__name__)

@app.route("/")
def beranda():
    return "beranda"

@app.route("/about")
def beranda():
    return "tentang aplikasi python"

if __name__ == "__main__":
    app.run()

