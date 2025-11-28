# 🚀 XEN Deploy - Website Deployment Tool

XEN Deploy allows you to deploy any public website URL to **Vercel** automatically.
Just enter the site URL, choose a short-name, and the tool deploys it and generates:

- ✔ Public deployment URL
- ✔ QR code
- ✔ Deployment history
- ✔ Dashboard to manage all deployments

---

## 📦 Installation Steps

### 1️⃣ Install Python (if not installed)

Download from: https://www.python.org

Make sure to check:
☑ "Add Python to PATH"

---

### 2️⃣ Extract This Project

Unzip the folder anywhere (Desktop is fine).

---

### 3️⃣ Create a Virtual Environment

Open the project folder in **VS Code**.

Then open the terminal and run:

python -m venv venv

---

### 4️⃣ Install Required Packages

Run:

pip install -r requirements.txt

### 5️⃣ Add Your Vercel Credentials

Create a file named `.env` inside the project folder.

Add:
VERCEL_TOKEN=your_vercel_token_here
TEAM_ID=your_team_id_here

You can get your token from:  
https://vercel.com/account/tokens

TEAM_ID is optional — if you don’t use a team, leave it blank:
TEAM_ID=

### 6️⃣ Run the Application

In the terminal:
python app.py

Click the link or open it in Chrome.

---

## 🧪 Usage

1. Enter a website URL (example: `https://httpbin.org/html`)
2. Enter a short name (example: `testsite`)
3. Optional: add a description
4. Click **Deploy Website**

> Deployment may take a few seconds — you'll see a loading animation.

Then you get:

✔ Public link  
✔ Copy button  
✔ QR code  
✔ Delete option

---

## 📊 Dashboard

Click **"View Dashboard"** to see all previous deployments.

From the dashboard you can:

- Copy deployment link
- Delete deployment
- View status

---

## 🗑 Resetting Deployments

If you want a fresh start, delete:
