import requests


IGNORE_FOLDERS = [
    "node_modules",
    "dist",
    "build",
    ".next",
    "venv"
]

IGNORE_EXTENSIONS = [
    ".log",
    ".pyc",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif"
]


headers = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "repo-fetcher"
}


def should_ignore(path: str):

    for folder in IGNORE_FOLDERS:
        if f"/{folder}/" in f"/{path}/":
            return True

    for ext in IGNORE_EXTENSIONS:
        if path.endswith(ext):
            return True

    return False



def get_repo_files(repo_url: str):

    parts = repo_url.replace(
        "https://github.com/",
        ""
    ).split("/")

    if len(parts) < 2:
        raise ValueError("Invalid GitHub repo URL")

    owner = parts[0]
    repo = parts[1]

    repo_api = f"https://api.github.com/repos/{owner}/{repo}"
    repo_info = requests.get(repo_api, headers=headers).json()
    default_branch = repo_info["default_branch"]

    api_url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/{default_branch}?recursive=1"

    response = requests.get(
        api_url,
        headers=headers
    )

    if response.status_code != 200:
        return {"error": response.text}

    data = response.json()
    tree = data.get("tree", [])

    documents = []

    for item in tree:

        if item["type"] != "blob":
            continue

        path = item["path"]

        if should_ignore(path):
            continue

        raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/main/{path}"

        raw_response = requests.get(raw_url)

        if raw_response.status_code != 200:
            continue

        documents.append({
            "file_path": path,
            "content": raw_response.text
        })

    return {
        "owner": owner,
        "repo": repo,
        "documents": documents
    }