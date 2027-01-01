#!/usr/bin/env python3
import json, os, re, sys, urllib.request, urllib.parse, urllib.error

API = 'https://api.github.com'
TOKEN = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
TOPIC = os.environ.get('DISCOVERY_TOPIC', 'local-ai-lab')
SELF = os.environ.get('GITHUB_REPOSITORY', '')
INDEX = os.environ.get('INDEX_FILE', 'INDEX.md')
MAX_REPOS = 200

def request(path, accept='application/vnd.github+json'):
    headers = {'Accept': accept, 'User-Agent': 'local-ai-lab-index-bot'}
    if TOKEN:
        headers['Authorization'] = 'Bearer ' + TOKEN
    req = urllib.request.Request(API + path, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()

def get_json(path):
    return json.loads(request(path).decode('utf-8'))

def clean(value, limit, default=''):
    if not isinstance(value, str):
        return default
    value = value.replace('\r', ' ').replace('\n', ' ').replace('\t', ' ')
    value = re.sub(r'\s+', ' ', value).strip()
    value = value.replace('|', '\\|').replace('<', '&lt;').replace('>', '&gt;')
    return value[:limit] or default

def valid_https_url(url, allowed_hosts=None):
    if not isinstance(url, str) or not url.startswith('https://'):
        return False
    try:
        parsed = urllib.parse.urlparse(url)
    except ValueError:
        return False
    if not parsed.netloc:
        return False
    return (not allowed_hosts) or parsed.netloc.lower() in allowed_hosts

def get_manifest(full_name):
    try:
        raw = request('/repos/{}/contents/.local-ai-lab.json'.format(full_name), accept='application/vnd.github.raw+json')
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise
    try:
        manifest = json.loads(raw.decode('utf-8'))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None
    return manifest if isinstance(manifest, dict) else None

def get_latest_release(full_name):
    try:
        rel = get_json('/repos/{}/releases/latest'.format(full_name))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise
    if not isinstance(rel, dict):
        return None
    url = rel.get('html_url', '')
    prefix = 'https://github.com/{}/releases/'.format(full_name)
    if not valid_https_url(url, {'github.com'}) or not url.startswith(prefix):
        return None
    return rel

def discover():
    query = urllib.parse.quote_plus('topic:' + TOPIC + ' archived:false')
    data = get_json('/search/repositories?q={}&sort=updated&order=desc&per_page=100'.format(query))
    return [item for item in data.get('items', []) if isinstance(item, dict) and item.get('full_name')]

def main():
    if not TOKEN:
        print('GH_TOKEN/GITHUB_TOKEN is required', file=sys.stderr)
        return 2
    rows = []
    for item in discover()[:MAX_REPOS]:
        full = item.get('full_name', '')
        if not full or full == SELF or item.get('archived') or item.get('disabled'):
            continue
        manifest = get_manifest(full)
        if manifest is None:
            print('skip (no valid manifest):', full)
            continue
        rel = get_latest_release(full)
        if rel is None:
            print('skip (no stable release):', full)
            continue
        name = clean(manifest.get('name', ''), 60, full)
        typ = clean(manifest.get('type', ''), 80, 'unspecified')
        devices = clean(manifest.get('devices', ''), 120, 'not stated')
        lic = clean(manifest.get('license', ''), 140, 'not stated')
        tested = clean(manifest.get('tested', ''), 80, 'not tested / not stated')
        issues = clean(manifest.get('issues', ''), 160, '—')
        hf = manifest.get('hf', '')
        hfcell = '[Hugging Face]({})'.format(hf) if hf and valid_https_url(hf, {'huggingface.co'}) else '—'
        repo_url = 'https://github.com/{}'.format(full)
        rel_url = rel['html_url']
        tag = clean(str(rel.get('tag_name', '')), 50, 'latest')
        row = '| [{}]({}) | {} | {} | [{}]({}) | {} | {} | {} | {} |'.format(name, repo_url, typ, devices, tag, rel_url, hfcell, lic, tested, issues)
        rows.append(row)
    rows.sort(key=str.lower)
    start = '<!-- AUTO-INDEX:START -->'
    end = '<!-- AUTO-INDEX:END -->'
    rendered = '\n'.join([start, '| Name | Type | Devices / Language | GitHub Release | Hugging Face (optional) | License / upstream source | Device-tested? | Known issues |', '|---|---|---|---|---|---|---|---|'] + rows + [end])
    with open(INDEX, encoding='utf-8') as fh:
        text = fh.read()
    pattern = re.compile(re.escape(start) + r'.*?' + re.escape(end), re.S)
    if not pattern.search(text):
        print('AUTO-INDEX markers not found in ' + INDEX, file=sys.stderr)
        return 3
    new_text = pattern.sub(lambda _: rendered, text, count=1)
    with open(INDEX, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(new_text)
    print('updated rows:', len(rows))
    return 0

if __name__ == '__main__':
    sys.exit(main())