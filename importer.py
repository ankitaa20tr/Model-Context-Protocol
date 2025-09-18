import os 
from dotenv import load_dotenv
load_dotenv() 
HF_TOKEN = os.environ.get("HF_TOKEN")

github_token = os.environ.get("GITHUB_TOKEN")
if not github_token:
    raise ValueError("GITHUB_TOKEN environment variable is required")

# using token
def nake_github_req():
    headers = {"Authorization": f"Bearer {github_token}"}

