#!/usr/bin/env python3
"""Synchronize, validate, and deliberately publish DESIGN and component modules."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

MARKER = '<!-- frontend-taste:v1 -->'
DEFAULT_REPO = 'Azhi-ss/frontend-taste'
MAX_BYTES = 128 * 1024
MAX_ASSET_BYTES = 512 * 1024
SHARED_SECTIONS = (
    '## 个人审美底座', '## 交互与动效品味',
    '## 响应式与可访问性', '## 验收清单',
)
REQUIRED_SECTIONS = (
    '## 个人审美底座', '## Comic 风格主题', '## 交互与动效品味',
    '## 响应式与可访问性', '## 验收清单',
)
THEME_HEADINGS = {
    'DESIGN.md': '## Comic 风格主题',
    'themes/scholarly-atlas.md': '## Scholarly Atlas 风格主题',
    'themes/cupertino-tonal.md': '## Cupertino Tonal 风格主题',
    'themes/spatial-studio.md': '## Spatial Studio 风格主题',
}
REQUIRED_FRONTMATTER = (
    'version:', 'name:', 'slug:', 'tags:', 'colors:',
    'typography:', 'radius:', 'motion:',
)
COMPONENT_SECTIONS = ('## 使用场景', '## 设计 Tokens', '## 可访问性', '## 参考实现')
COMPONENT_EXTENSIONS = {'.md', '.css', '.html', '.js', '.jsx', '.ts', '.tsx', '.svg'}
COMPONENT_IMPLEMENTATIONS = {'.css', '.html', '.js', '.jsx', '.ts', '.tsx', '.svg'}
COMPONENT_PATH = re.compile(
    r'components/([a-z0-9][a-z0-9-]*)/([A-Za-z0-9][A-Za-z0-9_.-]*)')
THEME_PATH = re.compile(r'themes/([a-z0-9][a-z0-9-]*)\.md')
TOKEN_PATH = re.compile(r'tokens/([a-z0-9][a-z0-9-]*)\.dtcg\.json')
ASSET_PATH = re.compile(r'assets/([a-z0-9][a-z0-9_-]*)\.(?:svg|png|jpg|jpeg|webp)')
SECRET_PATTERNS = (
    re.compile(r'gh[pousr]_[A-Za-z0-9]{20,}'),
    re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    re.compile(r'(?i)(?:api[_-]?key|access[_-]?token)\s*[:=]\s*[A-Za-z0-9_-]{16,}'),
)


class PublishError(RuntimeError):
    pass


def validate_style(text, label='DESIGN.md', theme_heading=None):
    if not text or MARKER not in text:
        raise PublishError(label + ' is missing the frontend-taste:v1 marker')
    if not text.startswith('---\n') or '\n---\n' not in text:
        raise PublishError(label + ' requires YAML front matter')
    frontmatter = text[4:].split('\n---\n', 1)[0]
    missing_keys = [key for key in REQUIRED_FRONTMATTER if key not in frontmatter]
    if missing_keys:
        raise PublishError(label + ' front matter is missing: ' + ', '.join(missing_keys))
    if len(text.encode('utf-8')) > MAX_BYTES:
        raise PublishError(label + ' exceeds 128 KiB; keep the canonical file focused')
    if len(text.splitlines()) > 240:
        raise PublishError(label + ' exceeds 240 lines; disclose implementation detail elsewhere')
    expected_theme = theme_heading or THEME_HEADINGS.get(label)
    required = SHARED_SECTIONS + ((expected_theme,) if expected_theme else ())
    missing = [heading for heading in required if heading not in text]
    if not expected_theme and not re.search(r'^## .+风格主题$', text, re.MULTILINE):
        missing.append('## <Theme> 风格主题')
    if missing:
        raise PublishError(label + ' is missing sections: ' + ', '.join(missing))
    if re.search(r'(?:/Users/|/home/)[^/\s]+', text):
        raise PublishError(label + ' contains a machine-specific home directory')
    if any(pattern.search(text) for pattern in SECRET_PATTERNS):
        raise PublishError(label + ' appears to contain a credential')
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
    paths, index = [], 0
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


ALLOWED_REPO_FILES = {
    'DESIGN.md', 'README.md', 'components/README.md', 'themes/README.md',
    'skills/frontend-taste-inject/SKILL.md',
    'skills/frontend-taste-inject/scripts/inject.py',
    'skills/frontend-taste-publish/SKILL.md',
    'skills/frontend-taste-publish/scripts/publish.py',
    'tests/test_frontend_taste.py',
}


def component_modules(paths):
    modules = set()
    for value in paths:
        if value in ALLOWED_REPO_FILES:
            continue
        if (THEME_PATH.fullmatch(value) or TOKEN_PATH.fullmatch(value)
                or ASSET_PATH.fullmatch(value)):
            continue
        match = COMPONENT_PATH.fullmatch(value)
        if not match or Path(value).suffix not in COMPONENT_EXTENSIONS:
            raise PublishError(
                'only DESIGN.md, themes/*, tokens/*.dtcg.json, and flat component modules may be published: '
                + value)
        modules.add(match.group(1))
    return sorted(modules)


def validate_themes(directory):
    themes_dir = directory / 'themes'
    theme_names = []
    if themes_dir.exists():
        if not themes_dir.is_dir():
            raise PublishError('themes must be a directory')
        index_file = themes_dir / 'README.md'
        if not index_file.is_file():
            raise PublishError('themes/README.md is required as the theme index')
        index_text = index_file.read_text(encoding='utf-8')
        validate_component_text(index_text, 'themes/README.md')
        for item in sorted(themes_dir.iterdir()):
            if item.name in ('README.md', '.DS_Store'):
                continue
            if not item.is_file():
                raise PublishError('themes must remain flat: ' + item.name)
            relative = item.relative_to(directory).as_posix()
            match = THEME_PATH.fullmatch(relative)
            if not match:
                raise PublishError('invalid theme file name: ' + relative)
            if '({})'.format(item.name) not in index_text:
                raise PublishError('theme is missing from themes/README.md: ' + item.name)
            validate_style(item.read_text(encoding='utf-8'), relative)
            theme_names.append(match.group(1))
    tokens_dir = directory / 'tokens'
    if tokens_dir.exists():
        if not tokens_dir.is_dir():
            raise PublishError('tokens must be a directory')
        for item in sorted(tokens_dir.iterdir()):
            if item.name == '.DS_Store':
                continue
            if not item.is_file():
                raise PublishError('tokens must remain flat: ' + item.name)
            relative = item.relative_to(directory).as_posix()
            if not TOKEN_PATH.fullmatch(relative):
                raise PublishError('invalid token file name: ' + relative)
            raw = item.read_text(encoding='utf-8')
            validate_component_text(raw, relative)
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError as error:
                raise PublishError(relative + ' is not valid JSON') from error
            if not isinstance(parsed, dict):
                raise PublishError(relative + ' must contain a JSON object')
    return theme_names


def validate_assets(directory):
    assets_dir = directory / 'assets'
    if not assets_dir.exists():
        return []
    if not assets_dir.is_dir():
        raise PublishError('assets must be a directory')
    names = []
    for item in sorted(assets_dir.iterdir()):
        if item.name == '.DS_Store':
            continue
        if not item.is_file():
            raise PublishError('assets must remain flat: ' + item.name)
        relative = item.relative_to(directory).as_posix()
        if not ASSET_PATH.fullmatch(relative):
            raise PublishError('invalid asset file name: ' + relative)
        size = item.stat().st_size
        if size == 0 or size > MAX_ASSET_BYTES:
            raise PublishError(relative + ' must be non-empty and <= 512 KiB')
        if item.suffix == '.svg':
            svg_text = item.read_text(encoding='utf-8')
            validate_component_text(svg_text, relative)
            if '<script' in svg_text.lower():
                raise PublishError(relative + ' must not contain <script>')
        names.append(item.name)
    return names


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
                  if item.is_file() and item.name not in ('README.md', '.DS_Store')]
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
        files = [item for item in module.iterdir() if item.name != '.DS_Store']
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
    result = subprocess.run(args, cwd=cwd, check=False, text=True, capture_output=capture)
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
    themes = validate_themes(directory)
    validate_assets(directory)
    modules = validate_components(directory)
    git(directory, 'diff', '--check', '--', *changed)
    git(directory, 'add', '--', *changed)
    git(directory, 'commit', '-m', message, '--', *changed)
    git(directory, 'push', 'origin', 'main')
    commit = git(directory, 'rev-parse', 'HEAD')
    return 'published commit={} content_sha256={} themes={} components={}'.format(
        commit, digest, ','.join(['comic'] + themes), ','.join(modules) or '-')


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
            themes = validate_themes(directory)
            validate_assets(directory)
            modules = validate_components(directory)
            print('DESIGN.md valid; content_sha256=' + digest)
            print('themes=' + ','.join(['comic'] + themes))
            print('components=' + (','.join(modules) or '-'))
        else:
            print(publish(directory, args.repo, args.message, args.reviewed))
        return 0
    except (PublishError, OSError, UnicodeError) as error:
        print('frontend-taste-publish: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
