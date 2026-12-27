"""Build README.md and the web page in docs/ from data/plugins.toml.

  python scripts/build.py            rebuild both from the saved stats
  python scripts/build.py --refresh  fetch stars and dates, and check every plugin first
  python scripts/build.py --check    fail if either one is out of date

--refresh needs PyYAML and a signed-in GitHub CLI (gh).
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys
import time
import tomllib
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "plugins.toml"
STATS = ROOT / "data" / "stats.json"
README = ROOT / "README.md"
TEMPLATE = ROOT / "scripts" / "page.html"
PAGE = ROOT / "docs" / "index.html"
RETIRED = {"deprecated", "broken", "unmaintained"}


def fetch(url, tries=4):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (awesome-list)"})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.read().decode("utf-8")
        except Exception as error:
            if getattr(error, "code", None) in (403, 404, 410) or attempt == tries - 1:
                raise
            time.sleep(5 * (attempt + 1))


def github_path(url):
    """Split a GitHub link into its repository and the path inside it."""
    match = re.match(r"https://github\.com/([^/]+)/([^/]+)(?:/(?:tree|blob)/[^/]+/(.+))?", url)
    return match and (match[1], match[2], urllib.parse.unquote(match[3] or ""))


def github_stats(urls):
    """Return stars, last commit date and archived state for each GitHub link."""
    fields = []
    for i, url in enumerate(urls):
        owner, name, path = map(json.dumps, github_path(url))
        path = "" if path == '""' else f", path: {path}"
        fields.append(
            f"r{i}: repository(owner: {owner}, name: {name}) {{ stargazerCount isArchived "
            f"defaultBranchRef {{ target {{ ... on Commit {{ history(first: 1{path}) "
            f"{{ nodes {{ committedDate }} }} }} }} }} }}"
        )
    result = subprocess.run(
        ["gh", "api", "graphql", "-f", "query={" + " ".join(fields) + "}"],
        capture_output=True, text=True, encoding="utf-8",
    )
    try:
        data = json.loads(result.stdout)["data"]
    except (ValueError, KeyError):
        sys.exit(f"GitHub request failed: {result.stderr.strip()}")
    stats = {}
    for i, url in enumerate(urls):
        repo = data[f"r{i}"]
        commits = repo and repo["defaultBranchRef"]["target"]["history"]["nodes"]
        stats[url] = commits and {
            "stars": repo["stargazerCount"],
            "updated": commits[0]["committedDate"][:10],
            "archived": repo["isArchived"],
        }
    return stats


def refresh(plugins):
    import yaml

    problems = []
    # If a site is down, keep the last good number instead of dropping it.
    previous = json.loads(STATS.read_text(encoding="utf-8")) if STATS.exists() else {"links": {}, "releases": {}}

    def index(url):
        try:
            return {str(p["id"]): str(p.get("date"))[:10] for p in yaml.safe_load(fetch(url))}
        except Exception as error:
            return error

    def retired_topics(ids):
        query = ",".join(ids)
        topics = json.loads(fetch(f"https://discourse.stashapp.cc/latest.json?topic_ids={query}"))
        return {
            str(topic["id"]): {t if isinstance(t, str) else t["name"] for t in topic["tags"]} & RETIRED
            for topic in topics["topic_list"]["topics"]
        }

    sources = sorted({p["source"] for p in plugins if "source" in p})
    urls = sorted({p["repo"] for p in plugins if github_path(p.get("repo", ""))})
    stats, retired, releases = {}, {}, {}
    with ThreadPoolExecutor(6) as pool:
        indexes = dict(zip(sources, pool.map(index, sources)))
    for start in range(0, len(urls), 40):
        stats.update(github_stats(urls[start : start + 40]))
    ids = [p["forum"].rsplit("/", 1)[1] for p in plugins]
    try:
        for start in range(0, len(ids), 30):  # the forum returns 30 topics per page
            retired.update(retired_topics(ids[start : start + 30]))
    except Exception as error:
        problems.append(f"Couldn't check the forum for retired plugins ({error})")
        retired = dict.fromkeys(ids)

    for plugin, topic in zip(plugins, ids):
        name, repo = plugin["name"], plugin.get("repo", "")
        if topic not in retired:
            problems.append(f"{name}: forum topic is gone")
        elif retired[topic]:
            problems.append(f"{name}: tagged {', '.join(sorted(retired[topic]))} on the forum")
        if "source" in plugin:
            if repo not in stats and plugin["forum"] in previous["releases"]:
                releases[plugin["forum"]] = previous["releases"][plugin["forum"]]
            found = indexes[plugin["source"]]
            if isinstance(found, Exception):
                problems.append(f"{name}: source failed ({found}) {plugin['source']}")
            elif plugin["plugin_id"] not in found:
                problems.append(f"{name}: {plugin['plugin_id']} is not in {plugin['source']}")
            elif repo not in stats and re.fullmatch(r"\d{4}-\d\d-\d\d", found[plugin["plugin_id"]]):
                # Not on GitHub, so use the release date the plugin's source gives.
                releases[plugin["forum"]] = found[plugin["plugin_id"]]
        if repo in stats and not stats[repo]:
            problems.append(f"{name}: code link not found {repo}")
        elif repo in stats and stats[repo]["archived"]:
            problems.append(f"{name}: repository is archived")

    links = {url: found or previous["links"].get(url) for url, found in sorted(stats.items())}
    saved = {
        "refreshed": datetime.date.today().isoformat(),
        "links": {url: {k: s[k] for k in ("stars", "updated")} for url, s in links.items() if s},
        "releases": dict(sorted(releases.items())),
    }
    STATS.write_text(json.dumps(saved, indent=1) + "\n", encoding="utf-8", newline="\n")
    return saved, problems


def anchor(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def parent(url):
    """Return the name and link of the repository that a code link belongs to."""
    match = re.match(r"(https://[^/]+/([^/]+/[^/]+))", url)
    return (match[2], match[1]) if match else (None, None)


def updated(plugin, stats):
    found = stats["links"].get(plugin.get("repo"))
    return found["updated"] if found else stats["releases"].get(plugin["forum"])


def refreshed(stats):
    date = datetime.date.fromisoformat(stats["refreshed"])
    return f"Stars and dates last refreshed on {date.day} {date:%B %Y}."


def month(date):
    return datetime.date.fromisoformat(date).strftime("%b&nbsp;%Y")


def render(sections, plugins, stats):
    def github(plugin):
        return stats["links"].get(plugin.get("repo"))

    def order(plugin):
        found = github(plugin)
        return (-found["stars"] if found else 1, plugin["name"].lower())

    toc, body, group = [], [], None
    for section in sections:
        entries = sorted((p for p in plugins if p["section"] == section["id"]), key=order)
        if not entries:
            continue
        if section["group"] != group:
            group = section["group"]
            toc.append(f"- [{group}](#{anchor(group)})")
            body.append(f"## {group}\n")
        toc.append(f"  - [{section['title']}](#{anchor(section['title'])})")
        body.append(f"### {section['title']}\n")
        if "note" in section:
            body.append(section["note"] + "\n")
        body.append("| Name | What it does | Repository | Stars | Updated |")
        body.append("| --- | --- | --- | ---: | --- |")
        for p in entries:
            found = github(p)
            date = updated(p, stats)
            repo, repo_url = parent(p.get("repo", ""))
            links = [f"[{label}]({p[key]})" for key, label in (("source", "Source"), ("repo", "Code")) if key in p]
            mark = "&nbsp;†" if p.get("by_maintainer") else ""
            body.append(
                f"| [{p['name']}]({p['forum']}){mark} "
                f"| {'<br>'.join(filter(None, [p['description'], ' · '.join(links)]))} "
                f"| {f'[{repo}]({repo_url})' if repo else '–'} "
                f"| {found['stars'] if found else '–'} | {month(date) if date else '–'} |"
            )
        body.append("")

    return {
        "toc": "\n".join(toc),
        "list": "\n".join(body).rstrip(),
        "date": refreshed(stats),
    }


def render_page(sections, plugins, stats):
    entries = []
    for p in plugins:
        repo, repo_url = parent(p.get("repo", ""))
        entry = {
            "name": p["name"], "description": p["description"], "section": p["section"],
            "forum": p["forum"], "source": p.get("source"), "code": p.get("repo"),
            "repo": repo, "repoUrl": repo_url, "mine": p.get("by_maintainer"),
            "stars": stats["links"].get(p.get("repo"), {}).get("stars"), "updated": updated(p, stats),
        }
        entries.append({k: v for k, v in entry.items() if v is not None})
    lines = ",\n".join(json.dumps(e, ensure_ascii=False) for e in entries)
    data = f'{{"sections": {json.dumps(sections, ensure_ascii=False)},\n"plugins": [\n{lines}\n]}}'
    page = TEMPLATE.read_text(encoding="utf-8")
    # Escape "<" so the data can never close its script tag.
    return page.replace("/*DATA*/", data.replace("<", "\\u003c")).replace("/*DATE*/", refreshed(stats))


def main():
    data = tomllib.loads(DATA.read_text(encoding="utf-8"))
    sections, plugins = data["section"], data["plugin"]
    known = {s["id"] for s in sections}
    topics = [p["forum"] for p in plugins]
    errors = [f"{p['name']}: unknown section {p['section']}" for p in plugins if p["section"] not in known]
    errors += [f"{t} is listed twice" for t in sorted({t for t in topics if topics.count(t) > 1})]
    if errors:
        sys.exit("\n".join(errors))

    problems = []
    if "--refresh" in sys.argv:
        stats, problems = refresh(plugins)
    else:
        stats = json.loads(STATS.read_text(encoding="utf-8"))

    old = new = README.read_text(encoding="utf-8")
    for key, text in render(sections, plugins, stats).items():
        pattern = rf"(<!-- {key}:start -->\n).*?(\n?<!-- {key}:end -->)"
        new, count = re.subn(pattern, lambda m: m[1] + text + "\n" + m[2].lstrip("\n"), new, flags=re.S)
        if count != 1:
            sys.exit(f"README.md needs exactly one {key} block")
    page = render_page(sections, plugins, stats)
    if "--check" in sys.argv:
        current = old == new and PAGE.exists() and PAGE.read_text(encoding="utf-8") == page
        sys.exit(0 if current else "Out of date. Run python scripts/build.py")
    README.write_text(new, encoding="utf-8", newline="\n")
    PAGE.parent.mkdir(exist_ok=True)
    PAGE.write_text(page, encoding="utf-8", newline="\n")
    print(f"{len(plugins)} entries written.")
    if problems:
        sys.exit("Needs attention:\n- " + "\n- ".join(problems))


if __name__ == "__main__":
    main()
