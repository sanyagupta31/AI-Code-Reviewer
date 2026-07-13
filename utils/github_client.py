import os
import requests
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(BASE_DIR, '.env')
load_dotenv(dotenv_path=env_path)
TOKEN=os.getenv("GITHUB_TOKEN")
OWNER=os.getenv("REPO_OWNER")
REPO_NAME=os.getenv("REPO_NAME")
HEADER = {"Authorization": f"token {TOKEN}",
          "Accept": "application/vnd.github.v3+json"}
MISSING_CONFIG = False
if not OWNER or not REPO_NAME:
    print("Warning: GITHUB_OWNER or GITHUB_REPO_NAME not set in environment. GitHub API calls will be skipped.")
    MISSING_CONFIG = True
def get_open_pull_requests():
    if MISSING_CONFIG:
        return []
    url=f"https://api.github.com/repos/{OWNER}/{REPO_NAME}/pulls?state=open"
    print(f"DEBUG: Requesting URL -> {url}")
    response=requests.get(url, headers=HEADER)
    if response.status_code==200:
        return response.json()
    else:
        print(f"Failed to fetch pull requests: {response.status_code} - {response.text}")
        return []
def get_pr_diff(pr_number):
    if MISSING_CONFIG:
        return None
    # Request the pull request diff content (raw diff) from the GitHub API.
    url = f"https://api.github.com/repos/{OWNER}/{REPO_NAME}/pulls/{pr_number}"
    # GitHub returns the diff when the Accept header is set to this media type
    diff_headers = HEADER.copy()
    diff_headers["Accept"] = "application/vnd.github.v3.diff"
    response = requests.get(url, headers=diff_headers)
    if response.status_code == 200:
        # Return the raw diff text so callers can analyze code changes
        return response.text
    else:
        print(f"Failed to fetch PR diff: {response.status_code} - {response.text}")
        return None
def post_pr_comment(pr_number, comment):
    if MISSING_CONFIG:
        print("Skipping post_pr_comment: missing GitHub configuration.")
        return False
    url=f"https://api.github.com/repos/{OWNER}/{REPO_NAME}/issues/{pr_number}/comments"
    data={"body": comment}
    response=requests.post(url, headers=HEADER, json=data)
    if response.status_code==201:
        print(f"Comment posted successfully on PR #{pr_number}")
        return True
    else:
        print(f"Failed to post comment: {response.status_code} - {response.text}")
        return False

