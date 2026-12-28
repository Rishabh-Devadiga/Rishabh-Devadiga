import os
import json
from pathlib import Path
from urllib.request import Request, urlopen

def render(repos, owner):
    rows = []
    for repo in repos:
        name = repo["name"]
        if (repo["private"] or repo["fork"] or repo["archived"]
                or name.lower() == owner.lower() or not repo["pushed_at"]):
            continue
        language = repo["language"] or "—"
        rows.append(f'| [{name}](https://github.com/{owner}/{name}) | {language} | {repo["pushed_at"][:10]} |')
        if len(rows) == 4:
            break
    if not rows:
        return f'[Explore my public repositories](https://github.com/{owner}?tab=repositories)'
    return '\n'.join(['| Project | Main language | Last push (UTC) |', '| :--- | :--- | ---: |', *rows])

def update(source, block):
    start, end = '<!-- recent:start -->', '<!-- recent:end -->'
    if source.count(start) != 1 or source.count(end) != 1 or source.index(start) >= source.index(end):
        raise ValueError("Check README markers")
    return source.split(start)[0] + start + '\n\n' + block + '\n\n' + end + source.split(end)[1]

if __name__ == '__main__':
    owner = os.environ["GITHUB_REPOSITORY_OWNER"]
    request = Request(f'https://api.github.com/users/{owner}/repos?type=owner&sort=pushed&direction=desc&per_page=100',
                      headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"]})
    with urlopen(request, timeout=20) as response:
        repos = json.load(response)
    path = Path("README.md")
    path.write_text(update(path.read_text(), render(repos, owner)))
