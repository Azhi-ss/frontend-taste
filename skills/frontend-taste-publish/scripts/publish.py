#!/usr/bin/env python3
"""Synchronize, validate, and deliberately publish DESIGN and component modules."""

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
    '## 个人审美底座', '## Comic 风格主题', '## 交互与动效品味',
    '## 响应式与可访问性', '## 验收清单',
)
REQUIRED_FRONTMATTER = (
    'version:', 'name:', 'slug:', 'tags:', 'colors:',
    'typography:', 'radius:', 'motion:',
)
COMPONENT_SECTIONS = ('## 使用场景', '## 设计 Tokens', '## 可访问性', '## 参考实现')
COMPONENT_EXTENSIONS = {'.md', '.css', '.html', '.js', '.jsx', '.ts', '.tsx', '.svg'}
COMPONENT_IMPLEMENTATIONS = {'.css', '.html', '.js', '.jsx', '.ts', '.tsx', '.svg'}
COMPONENT_PATH = re.compile(
    r'components/([a-z0-9][a-z0-9-]*)/([A-Za-z0-9][A-Za-z0-9_.-]*)')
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


def validate_component_text(text, label):
    if not text or '\x00' in text:
        raise PublishError(label + ' is empty or contains a NUL byte')
    if len(text.encode('utf-8')) > MAX_BYTES:
        raise PublishError(label + ' exceeds the 128 KiB module file budget')
    if re.search(r'(?:/Users/|/home/)[^/\s]+', text):
        raise PublishError(label + ' contains a machine-specific home directory')
    if any(pattern.search(text) for pattern in SECRET_PATTERNS):
        raise PublishError(label + ' appears to contain a credential')


def status_paths(status):
    entries = status.split('\x00')
    paths = []
    index = 0
    while index < len(entries):
        entry = entries[index]
        if not entry:
            index += 1
            continue
        paths.append(entry[3:])
        if entry[0] in ('R', 'C') and index + 1 < len(entries) and entries[index + 1]:
            paths.append(entries[index + 1])
            index += 2
        else:
            index += 1
    return paths


def component_modules(paths):
    modules = set()
    for value in paths:
        if value in ('DESIGN.md', 'components/README.md'):
            continue
        match = COMPONENT_PATH.fullmatch(value)
        if not match or Path(value).suffix not in COMPONENT_EXTENSIONS:
            raise PublishError('only DESIGN.md and flat, supported component modules may be published: '
                               + value)
        modules.add(match.group(1))
    return sorted(modules)


def validate_components(directory):
    root = directory / 'components'
    if not root.exists():
        return []
    if not root.is_dir():
        raise PublishError('components must be a directory')
    index_file = root / 'README.md'
    if not index_file.is_file():
        raise PublishError('components/README.md is required as the module index')
    index_text = index_file.read_text(encoding='utf-8')
    validate_component_text(index_text, 'components/README.md')
    unexpected = [item.name for item in root.iterdir()
                  if item.is_file() and item.name != 'README.md']
    if unexpected:
        raise PublishError('unexpected files at components root: ' + ', '.join(unexpected))
    modules = sorted(item for item in root.iterdir() if item.is_dir())
    for module in modules:
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', module.name):
            raise PublishError('invalid component module name: ' + module.name)
        if '({}/)'.format(module.name) not in index_text:
            raise PublishError('component is missing from components/README.md: ' + module.name)
        readme = module / 'README.md'
        if not readme.is_file():
            raise PublishError(module.name + ' requires README.md')
        readme_text = readme.read_text(encoding='utf-8')
        missing = [heading for heading in COMPONENT_SECTIONS if heading not in readme_text]
        if missing:
            raise PublishError(module.name + ' README is missing: ' + ', '.join(missing))
        files = list(module.iterdir())
        if any(not item.is_file() for item in files):
            raise PublishError(module.name + ' must remain a flat module directory')
        for item in files:
            relative = item.relative_to(directory).as_posix()
            component_modules([relative])
            validate_component_text(item.read_text(encoding='utf-8'), relative)
        if not any(item.suffix in COMPONENT_IMPLEMENTATIONS for item in files):
            raise PublishError(module.name + ' requires a reference implementation')
    return [module.name for module in modules]


def run(args, cwd=None, capture=True, strip=True):
    result = subprocess.run(args, cwd=cwd, check=False, text=True,
                            capture_output=capture)
    if result.returncode:
        detail = ((result.stderr or '') + (result.stdout or '')).strip()
        raise PublishError('command failed: {}\n{}'.format(' '.join(args), detail))
    if not capture:
        return ''
    return result.stdout.strip() if strip else result.stdout


def git(directory, *args, strip=True):
    return run(['git', '-C', str(directory), *args], strip=strip)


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
    status = git(directory, 'status', '--porcelain=v1', '-z', '-uall', strip=False)
    changed = status_paths(status)
    if not changed:
        return 'No design or component changes; nothing to publish.'
    component_modules(changed)
    modules = validate_components(directory)
    git(directory, 'diff', '--check', '--', *changed)
    git(directory, 'add', '--', *changed)
    git(directory, 'commit', '-m', message, '--', *changed)
    git(directory, 'push', 'origin', 'main')
    commit = git(directory, 'rev-parse', 'HEAD')
    return 'published commit={} content_sha256={} components={}'.format(
        commit, digest, ','.join(modules) or '-')


def default_repo_dir():
    configured = os.environ.get('FRONTEND_TASTE_DIR')
    if configured:
        return Path(configured)
    bundled_root = Path(__file__).resolve().parents[3]
    if (bundled_root / '.git').exists() and (bundled_root / 'DESIGN.md').is_file():
        return bundled_root
    return Path.home() / 'Projects' / 'frontend-taste'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('sync', 'check', 'publish'))
    parser.add_argument('--repo', default=os.environ.get('FRONTEND_TASTE_REPO', DEFAULT_REPO))
    parser.add_argument('--dir', type=Path, default=default_repo_dir())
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
            digest = validate_style((directory / 'DESIGN.md').read_text(encoding='utf-8'))
            modules = validate_components(directory)
            print('DESIGN.md valid; content_sha256=' + digest)
            print('components=' + (','.join(modules) or '-'))
        else:
            print(publish(directory, args.repo, args.message, args.reviewed))
        return 0
    except (PublishError, OSError, UnicodeError) as error:
        print('frontend-taste-publish: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
