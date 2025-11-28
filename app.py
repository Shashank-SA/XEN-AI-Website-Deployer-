from flask import Flask, render_template, request, redirect, url_for
from deployer import deploy_to_vercel, delete_from_vercel
import sqlite3, requests, os, base64
import qrcode
from io import BytesIO
from datetime import datetime

app = Flask(__name__)


# ---------------- DATABASE FUNCTIONS ---------------- #

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS deployments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            shortname TEXT,
            url TEXT,
            description TEXT,
            timestamp TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()


def save_deployment(shortname, url, description):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO deployments (shortname, url, description, timestamp, status) VALUES (?, ?, ?, ?, ?)",
              (shortname, url, description, datetime.now().strftime("%Y-%m-%d %H:%M"), "active"))
    conn.commit()
    conn.close()


def get_deployments():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT * FROM deployments ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return rows


def update_status(shortname):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("UPDATE deployments SET status=? WHERE shortname=?", ("deleted", shortname))
    conn.commit()
    conn.close()



# ---------------- ROUTES ---------------- #

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        url = request.form["site_url"]
        shortname = request.form["shortname"].lower()
        description = request.form.get("description", "")

        folder = f"downloaded_sites/{shortname}"
        os.makedirs(folder, exist_ok=True)

        html = requests.get(url).text
        with open(f"{folder}/index.html", "w", encoding="utf-8") as f:
            f.write(html)

        deployment_url = deploy_to_vercel(shortname, folder)

        qr = qrcode.make(deployment_url)
        buffer = BytesIO()
        qr.save(buffer, format="PNG")
        qr_code = base64.b64encode(buffer.getvalue()).decode()

        save_deployment(shortname, deployment_url, description)

        return render_template("deployed.html",
                               deployment_url=deployment_url,
                               qr_code=qr_code,
                               shortname=shortname,
                               description=description)

    return render_template("index.html")

@app.route("/test")
def test():
    return "Dashboard route exists."


@app.route("/dashboard")
def dashboard():
    deployments = get_deployments()
    return render_template("dashboard.html", deployments=deployments)



@app.route("/delete", methods=["POST"])
def delete_site():
    shortname = request.form["shortname"]
    delete_from_vercel(shortname)
    update_status(shortname)
    return redirect("/dashboard")



if __name__ == "__main__":
    app.run(debug=True)

