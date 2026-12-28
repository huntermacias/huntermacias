#!/usr/bin/env python3
"""Write the latest public releases of my apps into readme.md, between the two "releases" comments.

Reads only the public release lists of the repositories in APPS. If GitHub can't be reached, nothing is changed.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

README = Path(__file__).resolve().parents[1] / 'readme.md'
APPS = {
    'Spikeproof': 'huntermacias/spikeproof-releases',
    'Tessalore': 'huntermacias/tessalore-releases',
}
ROWS = 5
HOME = ZoneInfo('America/Los_Angeles')
BLOCK = re.compile(r'(<!-- releases:start -->\n).*?(<!-- releases:end -->)', re.S)


def fetch(repo):
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'huntermacias-profile'}
    if os.environ.get('GH_TOKEN'):
        headers['Authorization'] = f"Bearer {os.environ['GH_TOKEN']}"
    request = urllib.request.Request(f'https://api.github.com/repos/{repo}/releases?per_page=20', headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def table(releases):
    """releases: (app, release as GitHub's API gives it). Newest first, without drafts."""
    out = [(r['published_at'], app, r) for app, r in releases if not r.get('draft') and r.get('published_at')]
    out.sort(key=lambda row: row[0], reverse=True)
    lines = ['| Released | App | Version |', '| :--- | :--- | :--- |']
    for published, app, r in out[:ROWS]:
        day = datetime.fromisoformat(published.replace('Z', '+00:00')).astimezone(HOME)
        version = re.sub(r'[^0-9A-Za-z.+-]', '', r['tag_name']).removeprefix('v')
        url = f"https://github.com/{APPS[app]}/releases/tag/{r['tag_name']}"
        lines.append(f'| {day:%B} {day.day}, {day.year} | {app} | [{version}]({url}) |')
    return '\n'.join(lines) + '\n' if len(lines) > 2 else ''


def write(text, rows):
    if not BLOCK.search(text):
        raise ValueError('readme.md has lost its "releases" comments')
    return BLOCK.sub(lambda m: m[1] + rows + m[2], text)


def main():
    try:
        rows = table([(app, r) for app, repo in APPS.items() for r in fetch(repo)])
        if not rows:
            raise ValueError('no public releases found')
        README.write_text(write(README.read_text(encoding='utf-8'), rows), encoding='utf-8')
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as error:
        sys.exit(f'The releases were left as they are: {error}')
    print(rows)


if __name__ == '__main__':
    main()
