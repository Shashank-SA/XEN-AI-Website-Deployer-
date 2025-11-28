import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("VERCEL_TOKEN")


def deploy_to_vercel(project_name, folder_path):
    """
    Deploys a static website folder to Vercel using their REST API.
    Returns a deployment URL if successful.
    """

    if not TOKEN:
        print("❌ Missing Vercel Token in .env file")
        return None

    url = "https://api.vercel.com/v13/deployments"

    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    # Collect files
    files = {}
    for root, dirs, filenames in os.walk(folder_path):
        for filename in filenames:
            filepath = os.path.join(root, filename)
            relpath = os.path.relpath(filepath, folder_path)

            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    files[relpath] = f.read()
            except:
                print(f"⚠ Could not read: {filepath}")

    payload = {
       "name": project_name.split(".")[0].lower(),
        "projectSettings": {"framework": None},
        "files": [{"file": file, "data": content} for file, content in files.items()]
    }

    response = requests.post(url, headers=headers, data=json.dumps(payload))

    if response.status_code == 200:
        data = response.json()
        deployment_url = data.get("url")
        print(f"🚀 Deployment Successful → https://{deployment_url}")
        return f"https://{deployment_url}"
    else:
        print("❌ Deployment Failed:", response.text)
        return None
def delete_from_vercel(project_name):
    url = f"https://api.vercel.com/v9/projects/{project_name}"
    response = requests.delete(url, headers={"Authorization": f"Bearer {TOKEN}"})
    print("🗑 Deleted:", response.text)

