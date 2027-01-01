#!/usr/bin/env python3
import json, os, sys, uuid, urllib.request, urllib.parse, urllib.error, tempfile, pathlib

GITEE_API = 'https://gitee.com/api/v5'

def gh_request(path, accept='application/vnd.github+json'):
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    req = urllib.request.Request('https://api.github.com' + path, headers={'Accept': accept, 'User-Agent': 'local-ai-lab-release-sync', 'Authorization': 'Bearer ' + token})
    return urllib.request.urlopen(req, timeout=60)

def gitee_request(path, params=None, body=None, content_type=None):
    token = os.environ['GITEE_TOKEN']
    url = GITEE_API + path
    headers = {'User-Agent': 'local-ai-lab-release-sync', 'Accept': 'application/json'}
    if params is not None:
        url += '?' + urllib.parse.urlencode(dict(params, access_token=token))
    elif body is not None:
        if isinstance(body, dict):
            body = urllib.parse.urlencode(dict(body, access_token=token)).encode('utf-8')
            content_type = 'application/x-www-form-urlencoded'
        headers['Content-Type'] = content_type
    req = urllib.request.Request(url, data=body, headers=headers, method='POST' if body is not None else 'GET')
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode('utf-8', 'replace')[:400]
        raise RuntimeError('Gitee HTTP {}: {}'.format(exc.code, detail)) from None

def upload_attachment(release_id, name, data, content_type):
    token = os.environ['GITEE_TOKEN']
    boundary = '----local-ai-lab-' + uuid.uuid4().hex
    parts = []
    parts.append(('--' + boundary + '\r\nContent-Disposition: form-data; name="access_token"\r\n\r\n' + token + '\r\n').encode('utf-8'))
    parts.append(('--' + boundary + '\r\nContent-Disposition: form-data; name="file"; filename="' + name.replace('"', '') + '"\r\nContent-Type: ' + content_type + '\r\n\r\n').encode('utf-8'))
    parts.append(data)
    parts.append(('\r\n--' + boundary + '--\r\n').encode('ascii'))
    req = urllib.request.Request(GITEE_API + '/repos/{}/{}/releases/{}/attach_files'.format(os.environ['GITEE_OWNER'], os.environ['GITEE_REPO'], release_id), data=b''.join(parts), headers={'User-Agent': 'local-ai-lab-release-sync', 'Accept': 'application/json', 'Content-Type': 'multipart/form-data; boundary=' + boundary}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode('utf-8', 'replace')[:400]
        raise RuntimeError('Gitee upload HTTP {}: {}'.format(exc.code, detail)) from None

def attachment_names(release_id):
    data = gitee_request('/repos/{}/{}/releases/{}/attach_files'.format(os.environ['GITEE_OWNER'], os.environ['GITEE_REPO'], release_id), params={'per_page': 100})
    items = data if isinstance(data, list) else []
    names = set()
    for item in items:
        if isinstance(item, dict):
            n = item.get('name') or item.get('file_name') or item.get('filename')
            if n:
                names.add(n)
    return names

def main():
    for key in ('GITEE_TOKEN', 'GITEE_OWNER', 'GITEE_REPO', 'GITHUB_REPOSITORY', 'RELEASE_TAG'):
        if not os.environ.get(key):
            print('Missing environment variable: ' + key, file=sys.stderr)
            return 2
    tag = os.environ['RELEASE_TAG']
    gh_repo = os.environ['GITHUB_REPOSITORY']
    try:
        release = json.load(gh_request('/repos/{}/releases/tags/{}'.format(gh_repo, urllib.parse.quote(tag, safe=''))))
    except urllib.error.HTTPError as exc:
        print('GitHub release fetch failed: HTTP {}'.format(exc.code), file=sys.stderr)
        return 3
    gitee_rel = None
    releases = gitee_request('/repos/{}/{}/releases'.format(os.environ['GITEE_OWNER'], os.environ['GITEE_REPO']), params={'per_page': 100})
    if isinstance(releases, list):
        for item in releases:
            if isinstance(item, dict) and item.get('tag_name') == tag:
                gitee_rel = item
                break
    if gitee_rel is None:
        payload = {'tag_name': tag, 'name': release.get('name') or tag, 'body': release.get('body') or '', 'prerelease': 'true' if release.get('prerelease') else 'false', 'target_commitish': release.get('target_commitish') or 'main'}
        gitee_rel = gitee_request('/repos/{}/{}/releases'.format(os.environ['GITEE_OWNER'], os.environ['GITEE_REPO']), body=payload)
        print('Created Gitee release {} ({})'.format(tag, gitee_rel.get('id')), flush=True)
    else:
        print('Reusing Gitee release {} ({})'.format(tag, gitee_rel.get('id')), flush=True)
    rid = gitee_rel.get('id')
    if rid is None:
        print('Gitee release response has no id', file=sys.stderr)
        return 4
    existing = attachment_names(rid)
    for asset in release.get('assets', []):
        name = asset.get('name') or 'asset.bin'
        if name in existing:
            print('Skip existing attachment: ' + name, flush=True)
            continue
        if not asset.get('url'):
            print('Skip asset with no API url: ' + name, flush=True)
            continue
        with gh_request('/repos/{}/releases/assets/{}'.format(gh_repo, asset['id']), accept='application/octet-stream') as resp:
            data = resp.read()
        upload_attachment(rid, name, data, asset.get('content_type') or 'application/octet-stream')
        print('Uploaded attachment: {} ({} bytes)'.format(name, len(data)), flush=True)
    print('GITEE_SYNC_OK ' + tag, flush=True)
    return 0

if __name__ == '__main__':
    sys.exit(main())