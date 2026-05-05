import requests

def parse_repo_url(repo_url: str):
    parts = repo_url.strip("/").split("/")
    owner = parts[-2]
    repo = parts[-1]
    return owner, repo


def get_repo_tree(owner, repo):
    url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/main?recursive=1"
    
    response = requests.get(url)
    
    if response.status_code != 200:
        raise Exception("Failed to fetch repo tree")

    return response.json()["tree"]

def is_valid_file(path):
    allowed_extensions = [".py", ".js", ".ts", ".md", ".json", ".txt"]
    return any(path.endswith(ext) for ext in allowed_extensions)

def fetch_file_content(owner, repo, path):
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/main/{path}"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.text
    return None

def fetch_repo_files(repo_url: str):
    owner, repo = parse_repo_url(repo_url)

    tree = get_repo_tree(owner, repo)

    files_data = []

    for item in tree:
        if item["type"] == "blob" and is_valid_file(item["path"]):
            
            content = fetch_file_content(owner, repo, item["path"])
            
            if content:
                files_data.append({
                    "path": item["path"],
                    "content": content
                })

    return files_data


files = fetch_repo_files("https://github.com/ArthSonani/RepoLens")
print(len(files))