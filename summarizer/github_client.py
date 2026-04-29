import requests
import base64
from django.conf import settings

HEADERS = {"Authorization": f"token {settings.GITHUB_TOKEN}"}
BASE = "https://api.github.com"

def fetch_repo_data(owner: str, repo: str) -> dict:
    base_url = f"{BASE}/repos/{owner}/{repo}"

    r = requests.get(base_url, headers=HEADERS).json()
    languages = requests.get(f"{base_url}/languages", headers=HEADERS).json()
    commits = requests.get(f"{base_url}/commits?per_page=10", headers=HEADERS).json()
    prs = requests.get(f"{base_url}/pulls?state=all&per_page=5", headers=HEADERS).json()
    issues = requests.get(f"{base_url}/issues?state=all&per_page=5", headers=HEADERS).json()

    readme_resp = requests.get(f"{base_url}/readme", headers=HEADERS).json()
    readme = base64.b64decode(readme_resp.get("content", "")).decode("utf-8", errors="ignore")[:3000]

    return {
        "name": r.get("name"),
        "description": r.get("description"),
        "stars": r.get("stargazers_count"),
        "forks": r.get("forks_count"),
        "languages": list(languages.keys()),
        "readme_excerpt": readme,
        "recent_commits": [c["commit"]["message"][:100] for c in commits if isinstance(c, dict)],
        "open_issues": r.get("open_issues_count"),
        "pr_titles": [p["title"] for p in prs if isinstance(p, dict)],
        "issue_titles": [i["title"] for i in issues if isinstance(i, dict) and "pull_request" not in i],
    }