#!/usr/bin/env python3
"""Synchronize, validate, and deliberately publish the canonical DESIGN.md."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

MARKER = '<!-- frontend-taste:v1 -->'
DEFAULT_REPO = 'Azhi-ss/frontend-taste'
MAX_BYTES = 128 * 1024
REQUIRED_SECTIONS = (
    '## 设计罗盘', '## 信息架构', '## Comic 视觉语言',
    '## 交互逻辑', '## 验收清单',
)
REQUIRED_FRONTMATTER = (
    'version:', 'name:', 'slug:', 'tags:', 'colors:',
    'typography:', 'radius:', 'motion:',
)
SECRET_PATTERNS = (
    re.compile(r'gh[pousr]_[A-Za-z0-9]{20,}'),
    re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    re.compile(r'(?i)(?:api[_-]?key|access[_-]?token)\s*[:=]\s*[A-Za-z0-9_-]{16,}'),
)


class PublishError(RuntimeError):
    pass


def validate_style(text):
    if not text or MARKER not in text:
        raise PublishError('DESIGN.md is missing the frontend-taste:v1 marker')
    if not text.startswith('---\n') or '\n---\n' not in text:
        raise PublishError('DESIGN.md requires YAML front matter')
    frontmatter = text[4:].split('\n---\n', 1)[0]
    missing_keys = [key for key in REQUIRED_FRONTMATTER if key not in frontmatter]
    if missing_keys:
        raise PublishError('DESIGN.md front matter is missing: ' + ', '.join(missing_keys))
    if len(text.encode('utf-8')) > MAX_BYTES:
        raise PublishError('DESIGN.md exceeds 128 KiB; keep the canonical file focused')
    if len(text.splitlines()) > 240:
        raise PublishError('DESIGN.md exceeds 240 lines; disclose implementation detail elsewhere')
    missing = [heading for heading in REQUIRED_SECTIONS if heading not in text]
    if missing:
        raise PublishError('DESIGN.md is missing sections: ' + ', '.join(missing))
    if re.search(r'(?:/Users/|/home/)[^/\s]+', text):
        raise PublishError('DESIGN.md contains a machine-specific home directory')
    if any(pattern.search(text) for pattern in SECRET_PATTERNS):
        raise PublishError('DESIGN.md appears to contain a credential')
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def run(args, cwd=None, capture=True):
    result = subprocess.run(args, cwd=cwd, check=False, text=True,
                            capture_output=capture)
    if result.returncode:
        detail = ((result.stderr or '') + (result.stdout or '')).strip()
        raise PublishError('command failed: {}\n{}'.format(' '.join(args), detail))
    return result.stdout.strip() if capture else ''


def git(directory, *args):
    return run(['git', '-C', str(directory), *args])


def repo_matches(remote, expected):
    match = re.search(
        r'(?:github\.com[:/])([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?$',
        remote.strip())
    return bool(match and match.group(1).lower() == expected.lower())


def checked_repo(directory, expected):
    if not directory.is_dir():
        raise PublishError('local repository does not exist: ' + str(directory))
    remote = git(directory, 'remote', 'get-url', 'origin')
    if not repo_matches(remote, expected):
        raise PublishError('origin is not the configured frontend-taste repository')
    if git(directory, 'branch', '--show-current') != 'main':
        raise PublishError('publish requires the main branch')


def sync(directory, repo):
    if not directory.exists():
        directory.parent.mkdir(parents=True, exist_ok=True)
        run([os.environ.get('GH_CLI', 'gh'), 'repo', 'clone', repo, str(directory)])
    checked_repo(directory, repo)
    if git(directory, 'status', '--porcelain'):
        raise PublishError('sync requires a clean worktree')
    git(directory, 'pull', '--ff-only', 'origin', 'main')
    return directory


def publish(directory, repo, message, reviewed):
    if not reviewed:
        raise PublishError('review the complete diff, then rerun with --reviewed')
    checked_repo(directory, repo)
    style_file = directory / 'DESIGN.md'
    digest = validate_style(style_file.read_text(encoding='utf-8'))
    git(directory, 'fetch', 'origin', 'main')
    if git(directory, 'rev-parse', 'HEAD') != git(directory, 'rev-parse', 'origin/main'):
        raise PublishError('local HEAD differs from origin/main; reconcile before publishing')
    status = git(directory, 'status', '--porcelain=v1', '-z')
    changed = [entry[3:] for entry in status.split('\x00') if entry]
    if not changed:
        return 'DESIGN.md unchanged; nothing to publish.'
    if changed != ['DESIGN.md']:
        raise PublishError('only DESIGN.md may be changed by this skill: ' + ', '.join(changed))
    git(directory, 'diff', '--check', '--', 'DESIGN.md')
    git(directory, 'add', '--', 'DESIGN.md')
    git(directory, 'commit', '-m', message, '--', 'DESIGN.md')
    git(directory, 'push', 'origin', 'main')
    commit = git(directory, 'rev-parse', 'HEAD')
    return 'published commit={} content_sha256={}'.format(commit, digest)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('sync', 'check', 'publish'))
    parser.add_argument('--repo', default=os.environ.get('FRONTEND_TASTE_REPO', DEFAULT_REPO))
    parser.add_argument('--dir', type=Path, default=Path(os.environ.get(
        'FRONTEND_TASTE_DIR', str(Path.home() / 'Projects' / 'frontend-taste'))))
    parser.add_argument('--message', default='Update frontend design taste')
    parser.add_argument('--reviewed', action='store_true')
    args = parser.parse_args(argv)
    directory = args.dir.expanduser().resolve()
    try:
        if not re.fullmatch(r'(?!\.{1,2}/)[A-Za-z0-9_.-]+/(?!\.{1,2}$)[A-Za-z0-9_.-]+', args.repo):
            raise PublishError('repository must have the form owner/name')
        if args.action == 'sync':
            print(sync(directory, args.repo))
        elif args.action == 'check':
            checked_repo(directory, args.repo)
            print('DESIGN.md valid; content_sha256=' + validate_style(
                (directory / 'DESIGN.md').read_text(encoding='utf-8')))
        else:
            print(publish(directory, args.repo, args.message, args.reviewed))
        return 0
    except (PublishError, OSError, UnicodeError) as error:
        print('frontend-taste-publish: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
