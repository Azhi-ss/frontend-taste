#!/usr/bin/env python3
"""Fetch the user's canonical frontend taste or named theme into the agent's context."""

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote

MARKER = '<!-- frontend-taste:v1 -->'
MAX_BYTES = 128 * 1024
DEFAULT_REPO = 'Azhi-ss/frontend-taste'
THEME_PATHS = {
    'comic': 'DESIGN.md',
    'scholarly-atlas': 'themes/scholarly-atlas.md',
    'atlas': 'themes/scholarly-atlas.md',
    'cupertino-tonal': 'themes/cupertino-tonal.md',
    'cupertino': 'themes/cupertino-tonal.md',
    'clean': 'themes/cupertino-tonal.md',
    'spatial-studio': 'themes/spatial-studio.md',
    'studio': 'themes/spatial-studio.md',
    'spatial': 'themes/spatial-studio.md',
    'bohrium': 'themes/spatial-studio.md',
}


class TasteError(RuntimeError):
    pass


class CacheMissError(TasteError):
    pass


def resolve_target_path(path_arg, theme_arg):
    if theme_arg:
        key = theme_arg.strip().lower()
        if key not in THEME_PATHS:
            raise TasteError(
                'unknown theme {!r}; supported: comic, cupertino-tonal (clean), scholarly-atlas (atlas), spatial-studio (studio)'.format(
                    theme_arg))
        resolved = THEME_PATHS[key]
        if path_arg is not None and path_arg != resolved:
            raise TasteError('--theme cannot be combined with a conflicting --path')
        return resolved
    if path_arg is not None:
        return path_arg
    return os.environ.get('FRONTEND_TASTE_PATH', 'DESIGN.md')


def validate_style(text, path='DESIGN.md'):
    is_auxiliary = (
        path in ('README.md', 'components/README.md', 'themes/README.md')
        or bool(re.fullmatch(
            r'components/[a-z0-9][a-z0-9-]*/[A-Za-z0-9][A-Za-z0-9_.-]*', path))
        or bool(re.fullmatch(r'tokens/[a-z0-9][a-z0-9-]*\.dtcg\.json', path))
    )
    if not text:
        raise TasteError(path + ' is empty')
    if '\x00' in text:
        raise TasteError(path + ' contains a NUL byte')
    if len(text.encode('utf-8')) > MAX_BYTES:
        raise TasteError(path + ' exceeds the 128 KiB context budget')
    if path.endswith('.json'):
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError as error:
            raise TasteError(path + ' is not valid JSON') from error
        if not isinstance(parsed, dict):
            raise TasteError(path + ' must contain a JSON object')
        return text
    if not is_auxiliary and MARKER not in text:
        raise TasteError(path + ' is missing the frontend-taste:v1 marker')
    return text


def valid_repo(value):
    if not re.fullmatch(r'(?!\.{1,2}/)[A-Za-z0-9_.-]+/(?!\.{1,2}$)[A-Za-z0-9_.-]+', value):
        raise TasteError('repository must have the form owner/name')
    return value


def valid_path(value):
    path = Path(value)
    if path.is_absolute() or not value or '..' in path.parts or '\\' in value:
        raise TasteError('style path must be a safe repository-relative file')
    return value


def repo_matches_remote(remote, expected):
    match = re.search(
        r'(?:github\.com[:/])([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?$',
        remote.strip())
    return bool(match and match.group(1).lower() == expected.lower())


def cache_files(cache_root, repo, path, ref):
    identity = '\0'.join((repo, path, ref))
    key = hashlib.sha256(identity.encode()).hexdigest()[:20]
    folder = cache_root / repo.replace('/', '-') / key
    return folder / 'style.md', folder / 'metadata.json'


def fetch_live(repo, path, ref):
    endpoint = 'repos/{}/contents/{}?ref={}'.format(
        repo, quote(path, safe='/'), quote(ref, safe=''))
    try:
        result = subprocess.run(
            [os.environ.get('GH_CLI', 'gh'), 'api', endpoint],
            check=False, capture_output=True, text=True, timeout=30)
    except FileNotFoundError as error:
        raise TasteError('GitHub CLI (gh) is not installed') from error
    except subprocess.TimeoutExpired as error:
        raise TasteError('GitHub request timed out') from error
    if result.returncode:
        detail = (result.stderr or result.stdout).strip()[-500:]
        raise TasteError('GitHub request failed: ' + detail)
    try:
        payload = json.loads(result.stdout)
        if payload.get('type') != 'file' or payload.get('encoding') != 'base64':
            raise TasteError('GitHub response is not a base64 file')
        raw = base64.b64decode(re.sub(r'\s+', '', payload['content']), validate=True)
        text = validate_style(raw.decode('utf-8'), path)
    except (KeyError, ValueError, UnicodeError, json.JSONDecodeError) as error:
        raise TasteError('GitHub returned an invalid ' + path + ' response') from error
    return text, {
        'repository': repo,
        'path': path,
        'ref': ref,
        'git_blob_sha': str(payload.get('sha') or 'unknown'),
        'content_sha256': hashlib.sha256(raw).hexdigest(),
    }


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent,
                                     delete=False) as handle:
        handle.write(text)
        temporary = Path(handle.name)
    os.replace(temporary, path)


def save_cache(cache_root, text, metadata):
    style_file, metadata_file = cache_files(
        cache_root, metadata['repository'], metadata['path'], metadata['ref'])
    atomic_write(style_file, text)
    atomic_write(metadata_file, json.dumps(metadata, ensure_ascii=False, indent=2))


def load_cache(cache_root, repo, path, ref):
    style_file, metadata_file = cache_files(cache_root, repo, path, ref)
    try:
        text = validate_style(style_file.read_text(encoding='utf-8'), path)
        metadata = json.loads(metadata_file.read_text(encoding='utf-8'))
        digest = hashlib.sha256(text.encode('utf-8')).hexdigest()
        if metadata.get('content_sha256') != digest:
            raise TasteError('cached ' + path + ' hash does not match its metadata')
        if any(metadata.get(key) != value for key, value in
               (('repository', repo), ('path', path), ('ref', ref))):
            raise TasteError('cached ' + path + ' identity does not match the request')
        return text, metadata
    except FileNotFoundError as error:
        raise CacheMissError('no matching offline cache is available') from error
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise TasteError('offline cache is unreadable') from error


def default_local_candidates():
    candidates = []
    configured = os.environ.get('FRONTEND_TASTE_DIR')
    if configured:
        candidates.append(Path(configured).expanduser())
    bundled_root = Path(__file__).resolve().parents[3]
    if (bundled_root / 'DESIGN.md').is_file():
        candidates.append(bundled_root)
    candidates.append(Path.home() / 'Projects' / 'frontend-taste')
    return candidates


def load_local(local_dir, repo, path, ref):
    candidates = [Path(local_dir).expanduser()] if local_dir else default_local_candidates()
    for candidate in candidates:
        if not candidate.is_dir():
            continue
        root = candidate.resolve()
        target = (root / path).resolve()
        try:
            target.relative_to(root)
        except ValueError:
            continue
        if not target.is_file():
            continue
        if (root / '.git').exists():
            remote = subprocess.run(
                ['git', '-C', str(root), 'remote', 'get-url', 'origin'],
                check=False, capture_output=True, text=True, timeout=5)
            if remote.returncode == 0 and not repo_matches_remote(remote.stdout, repo):
                continue
        elif not local_dir and repo.lower() != DEFAULT_REPO.lower():
            continue
        raw = target.read_bytes()
        text = validate_style(raw.decode('utf-8'), path)
        blob = subprocess.run(
            ['git', '-C', str(root), 'hash-object', '--', str(target)],
            check=False, capture_output=True, text=True, timeout=5)
        git_blob = blob.stdout.strip() if blob.returncode == 0 and blob.stdout.strip() else 'local'
        return text, {
            'repository': repo,
            'path': path,
            'ref': ref,
            'git_blob_sha': git_blob,
            'content_sha256': hashlib.sha256(raw).hexdigest(),
        }
    raise TasteError('no matching offline cache or local workspace is available')


def render(text, metadata, status, warning=None):
    fields = dict(metadata)
    fields['source_status'] = status
    if warning:
        fields['warning'] = warning
    lines = ['[frontend-taste]']
    lines += ['{}={}'.format(key, fields[key]) for key in (
        'repository', 'path', 'ref', 'source_status', 'git_blob_sha',
        'content_sha256') if key in fields]
    if warning:
        lines.append('warning=' + warning.replace('\n', ' '))
    lines.append('[/frontend-taste]')
    return '\n'.join(lines) + '\n' + text


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default=os.environ.get('FRONTEND_TASTE_REPO', DEFAULT_REPO))
    parser.add_argument('--theme', default=os.environ.get('FRONTEND_TASTE_THEME'),
                        help='named visual theme: comic (default), cupertino-tonal (clean), scholarly-atlas (atlas), or spatial-studio (studio)')
    parser.add_argument('--path', default=None,
                        help='repository-relative file path (DESIGN.md, themes/*, components/*)')
    parser.add_argument('--ref', default=os.environ.get('FRONTEND_TASTE_REF', 'main'))
    parser.add_argument('--require-live', action='store_true',
                        help='fail instead of using a previously verified cache or local checkout')
    parser.add_argument('--local-dir', type=Path, default=None,
                        help='optional local frontend-taste workspace fallback when offline')
    parser.add_argument('--cache-dir', type=Path,
                        default=Path(os.environ.get(
                            'FRONTEND_TASTE_CACHE',
                            Path(os.environ.get('XDG_CACHE_HOME', Path.home() / '.cache'))
                            / 'frontend-taste')))
    args = parser.parse_args(argv)
    try:
        resolved_path = resolve_target_path(args.path, args.theme)
        repo, path = valid_repo(args.repo), valid_path(resolved_path)
        try:
            text, metadata = fetch_live(repo, path, args.ref)
            save_cache(args.cache_dir, text, metadata)
            output = render(text, metadata, 'live')
        except TasteError as live_error:
            if args.require_live:
                raise
            try:
                text, metadata = load_cache(args.cache_dir, repo, path, args.ref)
                output = render(text, metadata, 'offline_cache', str(live_error))
            except CacheMissError:
                text, metadata = load_local(args.local_dir, repo, path, args.ref)
                output = render(text, metadata, 'local_workspace', str(live_error))
        sys.stdout.write(output)
        return 0
    except TasteError as error:
        print('frontend-taste-inject: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
