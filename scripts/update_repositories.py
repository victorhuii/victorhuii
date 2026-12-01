"""Refresh the public repository directory; no credentials or private metadata used."""
import argparse
import html
import json
from pathlib import Path
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
OWNER='victorhuii'

def render(rows):
    names=[r['name'] for r in rows]
    if len(set(n.casefold() for n in names))!=len(names):
        raise ValueError('duplicate repository')
    text='# All public repositories\n\n[Profile](README.md) · [Project case studies](CATALOG.md) · [Repository data](repositories.json)\n\n'
    text+=f'{len(rows)} public repositories. This includes portfolio projects, websites and personal experiments. Existing private repositories retain their visibility.\n\n'
    text+='| Repository | Description |\n| --- | --- |\n'
    for repo in rows:
        if repo['html_url']!=f"https://github.com/{OWNER}/{repo['name']}":
            raise ValueError('unexpected repository owner or URL')
        description=html.escape(repo['description'] or '—').replace('|','&#124;').replace('\n',' ').replace('\r',' ')
        text+=f"| [{repo['name']}]({repo['html_url']}){' (fork)' if repo['fork'] else ''} | {description} |\n"
    text+='\nThe [Agensi research skill](https://github.com/victorhuii/market-research-lab/tree/main/agensi) is part of MarketLab rather than a duplicate repository.\n'
    return text

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='check existing data and generated directory without network access')
    args=parser.parse_args()
    if args.check:
        rows=json.loads((ROOT/'repositories.json').read_text())
        if (ROOT/'REPOSITORIES.md').read_text()!=render(rows):
            parser.exit(1,'Repository directory is stale. Run this script without --check.\n')
    else:
        rows=[]
        for page in range(1,101):
            request=urllib.request.Request(f'https://api.github.com/users/{OWNER}/repos?type=owner&per_page=100&page={page}',headers={'User-Agent':'victorhuii-repository-directory','Accept':'application/vnd.github+json'})
            with urllib.request.urlopen(request,timeout=30) as response:
                batch=json.load(response)
            rows.extend({k:r.get(k) for k in ['name','html_url','description','fork','homepage']} for r in batch if not r.get('private',True))
            if len(batch)<100:break
        rows.sort(key=lambda r:r['name'].casefold())
        text=render(rows)
        (ROOT/'repositories.json').write_text(json.dumps(rows,indent=2)+'\n')
        (ROOT/'REPOSITORIES.md').write_text(text)
    print(f'{len(rows)} public repositories validated.')

if __name__=='__main__':main()
