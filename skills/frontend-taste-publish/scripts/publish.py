#!/usr/bin/env python3
"""Synchronize, validate (google-labs-code/design.md v0.5 spec), and publish DESIGN and modules."""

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

# Official google-labs-code/design.md v0.5 canonical section order & aliases
CANONICAL_SECTION_GROUPS = (
    ('Overview', 'Brand & Style'),
    ('Colors',),
    ('Typography',),
    ('Layout', 'Layout & Spacing'),
    ('Elevation & Depth', 'Elevation'),
    ('Shapes',),
    ('Motion & Micro-interaction', 'Motion & Micro-interactions', 'Motion'),
    ('Voice & Content Strategy',),
    ('Components',),
    ("Do's and Don'ts",),
)
SECTION_ORDER_MAP = {
    alias: index
    for index, group in enumerate(CANONICAL_SECTION_GROUPS)
    for alias in group
}
REQUIRED_CORE_SECTIONS = (
    'Overview', 'Colors', 'Typography', 'Layout',
    'Elevation & Depth', 'Shapes', 'Motion & Micro-interaction',
    'Components', "Do's and Don'ts",
)
VALID_TOP_YAML_KEYS = {
    'version', 'name', 'description', 'omitted',
    'colors', 'typography', 'rounded', 'spacing', 'motion', 'components',
}
REQUIRED_FRONTMATTER_KEYS = (
    'name', 'colors', 'typography', 'rounded', 'spacing', 'motion', 'components',
)
VALID_TYPOGRAPHY_KEYS = {
    'fontFamily', 'fontSize', 'fontWeight', 'lineHeight',
    'letterSpacing', 'fontFeature', 'fontVariation',
}
VALID_MOTION_KEYS = {'duration', 'delay', 'timingFunction'}
VALID_COMPONENT_PROPS = {
    'backgroundColor', 'textColor', 'typography', 'rounded',
    'padding', 'size', 'height', 'width',
}
DIMENSION_RE = re.compile(r'^-?(?:\d+(?:\.\d+)?|\.\d+)(?:px|em|rem)$')
DURATION_RE = re.compile(r'^(?:\d+(?:\.\d+)?|\.\d+)ms$')
TOKEN_REF_RE = re.compile(r'^\{([A-Za-z0-9_.-]+)\}$')
EXTERNAL_AT_REF_RE = re.compile(r'`@([^`\s#]+\.[A-Za-z0-9]+)(?:#([^`\s]+))?`')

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


def _strip_yaml_scalar(raw):
    val = raw.strip()
    if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
        return val[1:-1]
    if ' #' in val:
        val = val.split(' #', 1)[0].strip()
    return val


def parse_design_frontmatter(frontmatter, label='DESIGN.md'):
    """Parse nested YAML mapping front matter used by DESIGN.md without external deps."""
    root = {}
    stack = [(-1, root)]
    for lineno, raw_line in enumerate(frontmatter.splitlines(), 1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith('#'):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(' '))
        if '\t' in raw_line[:indent]:
            raise PublishError(f'{label}:{lineno}: tabs are not allowed in YAML indentation')
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if stripped.startswith('- '):
            item_val = _strip_yaml_scalar(stripped[2:])
            if not isinstance(parent, list):
                raise PublishError(f'{label}:{lineno}: unexpected YAML list item')
            parent.append(item_val)
            continue
        if ':' not in stripped:
            raise PublishError(f'{label}:{lineno}: invalid YAML line: {stripped}')
        key, rest = stripped.split(':', 1)
        key = _strip_yaml_scalar(key)
        rest = rest.strip()
        if not isinstance(parent, dict):
            raise PublishError(f'{label}:{lineno}: cannot set key {key!r} on list')
        if key in parent:
            raise PublishError(f'{label}:{lineno}: duplicate YAML key {key!r}')
        if not rest or rest.startswith('#'):
            # Look ahead to see if next non-empty line is a list item
            parent[key] = {}
            stack.append((indent, parent[key]))
        elif rest.startswith('[') and rest.endswith(']'):
            items = [_strip_yaml_scalar(x) for x in rest[1:-1].split(',') if x.strip()]
            parent[key] = items
        else:
            parent[key] = _strip_yaml_scalar(rest)
    return root


def _parse_srgb(color_str, label):
    value = color_str.strip()
    hex_match = re.fullmatch(r'#([0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})', value)
    if hex_match:
        h = hex_match.group(1)
        if len(h) == 3:
            r, g, b = (int(c * 2, 16) for c in h)
            return r, g, b, 1.0
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        a = int(h[6:8], 16) / 255.0 if len(h) == 8 else 1.0
        return r, g, b, a
    rgba_match = re.fullmatch(
        r'rgba?\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})(?:\s*,\s*([0-9.]+))?\s*\)',
        value)
    if rgba_match:
        r, g, b = (int(rgba_match.group(i)) for i in (1, 2, 3))
        a = float(rgba_match.group(4)) if rgba_match.group(4) is not None else 1.0
        if all(0 <= c <= 255 for c in (r, g, b)) and 0.0 <= a <= 1.0:
            return r, g, b, a
    if value == 'transparent':
        return 0, 0, 0, 0.0
    raise PublishError(f'{label}: unsupported or invalid CSS color token {color_str!r}')


def _relative_luminance(rgb):
    channels = []
    for c in rgb[:3]:
        v = c / 255.0
        channels.append(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(bg_rgb, fg_rgb):
    # Composite translucent foreground/background over white if alpha < 1
    def over_white(rgba):
        r, g, b, a = rgba
        return (
            round(r * a + 255 * (1 - a)),
            round(g * a + 255 * (1 - a)),
            round(b * a + 255 * (1 - a)),
        )
    l1 = _relative_luminance(over_white(bg_rgb))
    l2 = _relative_luminance(over_white(fg_rgb))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def _flatten_group(mapping, prefix, out, css_var_seen, label):
    for key, val in mapping.items():
        path = f'{prefix}.{key}' if prefix else key
        if isinstance(val, dict):
            _flatten_group(val, path, out, css_var_seen, label)
        else:
            css_name = path.replace('.', '-')
            if css_name in css_var_seen and css_var_seen[css_name] != path:
                raise PublishError(
                    f'{label}: flat/grouped token collision between {css_var_seen[css_name]!r} and {path!r}')
            css_var_seen[css_name] = path
            out[path] = val


def _resolve_token_path(tree, dotted_path):
    cur = tree
    for part in dotted_path.split('.'):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def validate_design_md_spec(data, body, label='DESIGN.md', base_dir=None):
    """Validate against official google-labs-code/design.md v0.5 specification."""
    unknown_top = set(data.keys()) - VALID_TOP_YAML_KEYS
    if unknown_top:
        raise PublishError(
            f'{label}: unknown top-level DESIGN.md YAML keys: {", ".join(sorted(unknown_top))}')
    missing_req = [k for k in REQUIRED_FRONTMATTER_KEYS if k not in data or not data[k]]
    if missing_req:
        raise PublishError(
            f'{label} front matter is missing: {", ".join(missing_req)}')
    if not isinstance(data['name'], str) or not data['name'].strip():
        raise PublishError(f'{label}: name must be a non-empty string')

    # 1. Colors: primary required, valid CSS colors, no flat/grouped collisions
    if not isinstance(data['colors'], dict):
        raise PublishError(f'{label}: colors must be a mapping')
    flat_colors = {}
    _flatten_group(data['colors'], '', flat_colors, {}, f'{label} colors')
    if not any(k == 'primary' or k.endswith('.primary') for k in flat_colors):
        raise PublishError(f'{label}: colors must define a primary color token')
    parsed_colors = {
        f'colors.{k}': _parse_srgb(str(v), f'{label} colors.{k}')
        for k, v in flat_colors.items()
    }

    # 2. Typography: objects with valid properties & px/em/rem dimensions
    if not isinstance(data['typography'], dict):
        raise PublishError(f'{label}: typography must be a mapping')
    typography_tokens = {}
    for key, val in data['typography'].items():
        if not isinstance(val, dict):
            raise PublishError(f'{label}: typography.{key} must be an object')
        bad_t = set(val.keys()) - VALID_TYPOGRAPHY_KEYS
        if bad_t:
            raise PublishError(
                f'{label}: typography.{key} has invalid keys: {", ".join(sorted(bad_t))}')
        for req_t in ('fontFamily', 'fontSize', 'fontWeight', 'lineHeight'):
            if req_t not in val:
                raise PublishError(f'{label}: typography.{key} requires {req_t}')
        if not DIMENSION_RE.fullmatch(str(val['fontSize'])):
            raise PublishError(f'{label}: typography.{key}.fontSize must use px/em/rem')
        try:
            int(str(val['fontWeight']))
        except ValueError as err:
            raise PublishError(f'{label}: typography.{key}.fontWeight must be numeric') from err
        lh = str(val['lineHeight'])
        if not (DIMENSION_RE.fullmatch(lh) or re.fullmatch(r'\d+(?:\.\d+)?', lh)):
            raise PublishError(f'{label}: typography.{key}.lineHeight invalid: {lh!r}')
        if 'letterSpacing' in val and not DIMENSION_RE.fullmatch(str(val['letterSpacing'])):
            raise PublishError(
                f'{label}: typography.{key}.letterSpacing must use px/em/rem (e.g. 0px)')
        typography_tokens[f'typography.{key}'] = val

    # 3. Rounded & Spacing
    flat_rounded = {}
    _flatten_group(data['rounded'], '', flat_rounded, {}, f'{label} rounded')
    for k, v in flat_rounded.items():
        if not DIMENSION_RE.fullmatch(str(v)):
            raise PublishError(f'{label}: rounded.{k} must use px/em/rem, got {v!r}')

    flat_spacing = {}
    _flatten_group(data['spacing'], '', flat_spacing, {}, f'{label} spacing')
    for k, v in flat_spacing.items():
        if not (DIMENSION_RE.fullmatch(str(v)) or re.fullmatch(r'\d+(?:\.\d+)?', str(v))):
            raise PublishError(f'{label}: spacing.{k} must be a Dimension or number, got {v!r}')

    # 4. Motion: purpose-named objects with ms duration/delay
    if not isinstance(data['motion'], dict):
        raise PublishError(f'{label}: motion must be a mapping')
    for key, val in data['motion'].items():
        if not isinstance(val, dict):
            raise PublishError(f'{label}: motion.{key} must be a Motion object')
        bad_m = set(val.keys()) - VALID_MOTION_KEYS
        if bad_m or 'duration' not in val or 'timingFunction' not in val:
            raise PublishError(f'{label}: motion.{key} requires duration and timingFunction')
        if not DURATION_RE.fullmatch(str(val['duration'])):
            raise PublishError(f'{label}: motion.{key}.duration must end in ms')
        if 'delay' in val and not DURATION_RE.fullmatch(str(val['delay'])):
            raise PublishError(f'{label}: motion.{key}.delay must end in ms')

    # 5. Components: 8 valid properties, broken-ref, contrast-ratio >= 4.5, zero orphaned-tokens
    if not isinstance(data['components'], dict):
        raise PublishError(f'{label}: components must be a mapping')
    referenced_colors = set()
    for comp_name, props in data['components'].items():
        if not isinstance(props, dict) or not props:
            raise PublishError(f'{label}: components.{comp_name} must be a non-empty mapping')
        bad_p = set(props.keys()) - VALID_COMPONENT_PROPS
        if bad_p:
            raise PublishError(
                f'{label}: components.{comp_name} has unsupported properties: {", ".join(sorted(bad_p))}')
        resolved_bg = None
        resolved_fg = None
        for prop_key, prop_val in props.items():
            sval = str(prop_val)
            ref_match = TOKEN_REF_RE.fullmatch(sval)
            if ref_match:
                ref_path = ref_match.group(1)
                target = _resolve_token_path(data, ref_path)
                if target is None:
                    raise PublishError(
                        f'{label}: broken token reference {{{ref_path}}} in components.{comp_name}.{prop_key}')
                if prop_key != 'typography' and isinstance(target, dict):
                    raise PublishError(
                        f'{label}: components.{comp_name}.{prop_key} references group {{{ref_path}}}')
                if ref_path.startswith('colors.'):
                    referenced_colors.add(ref_path)
                    if prop_key == 'backgroundColor':
                        resolved_bg = parsed_colors[ref_path]
                    elif prop_key == 'textColor':
                        resolved_fg = parsed_colors[ref_path]
            else:
                if prop_key in ('backgroundColor', 'textColor'):
                    rgba = _parse_srgb(sval, f'{label} components.{comp_name}.{prop_key}')
                    if prop_key == 'backgroundColor':
                        resolved_bg = rgba
                    else:
                        resolved_fg = rgba
                elif prop_key in ('rounded', 'padding', 'size', 'height', 'width'):
                    if not DIMENSION_RE.fullmatch(sval):
                        raise PublishError(
                            f'{label}: components.{comp_name}.{prop_key} must be a single Dimension (px/em/rem), got {sval!r}')
        if resolved_bg is not None and resolved_fg is not None and resolved_bg[3] > 0.0:
            ratio = contrast_ratio(resolved_bg, resolved_fg)
            if ratio < 4.5:
                raise PublishError(
                    f'{label}: components.{comp_name} fails WCAG AA contrast ({ratio:.2f}:1 < 4.5:1)')

    orphaned = sorted(set(parsed_colors.keys()) - referenced_colors)
    if orphaned:
        raise PublishError(
            f'{label}: orphaned color tokens never referenced in components: {", ".join(orphaned)}')

    # 6. Markdown ## Sections: no duplicates, canonical order, required core sections present
    headings = re.findall(r'^##\s+(.+?)\s*$', body, re.MULTILINE)
    if len(headings) != len(set(headings)):
        raise PublishError(f'{label}: duplicate ## section heading detected')
    seen_canonical_indices = []
    seen_canonical_names = set()
    for h in headings:
        if h in SECTION_ORDER_MAP:
            idx = SECTION_ORDER_MAP[h]
            if seen_canonical_indices and idx <= seen_canonical_indices[-1]:
                raise PublishError(
                    f'{label}: section "## {h}" is out of canonical google-labs-code/design.md order')
            seen_canonical_indices.append(idx)
            seen_canonical_names.add(CANONICAL_SECTION_GROUPS[idx][0])
    missing_sections = [s for s in REQUIRED_CORE_SECTIONS if s not in seen_canonical_names]
    if missing_sections:
        raise PublishError(
            f'{label} is missing sections: {", ".join(missing_sections)}')

    # 7. External @<path> references in prose
    for ref_file, _fragment in EXTERNAL_AT_REF_RE.findall(body):
        if ref_file.startswith('/') or '..' in Path(ref_file).parts:
            raise PublishError(f'{label}: external @-reference {ref_file!r} escapes directory')
        if base_dir is not None:
            resolved_target = (base_dir / ref_file).resolve()
            try:
                resolved_target.relative_to(base_dir.resolve())
            except ValueError as err:
                raise PublishError(f'{label}: @-reference {ref_file!r} escapes root') from err
            if not resolved_target.is_file():
                raise PublishError(f'{label}: broken external @-reference @{ref_file}')


def validate_style(text, label='DESIGN.md', base_dir=None):
    if not text or MARKER not in text:
        raise PublishError(label + ' is missing the frontend-taste:v1 marker')
    if not text.startswith('---\n') or '\n---\n' not in text:
        raise PublishError(label + ' requires YAML front matter')
    frontmatter, body = text[4:].split('\n---\n', 1)
    if len(text.encode('utf-8')) > MAX_BYTES:
        raise PublishError(label + ' exceeds 128 KiB; keep the canonical file focused')
    if len(text.splitlines()) > 260:
        raise PublishError(label + ' exceeds 260 lines; disclose implementation detail elsewhere')
    if re.search(r'(?:/Users/|/home/)[^/\s]+', text):
        raise PublishError(label + ' contains a machine-specific home directory')
    if any(pattern.search(text) for pattern in SECRET_PATTERNS):
        raise PublishError(label + ' appears to contain a credential')
    parsed_yaml = parse_design_frontmatter(frontmatter, label)
    validate_design_md_spec(parsed_yaml, body, label, base_dir=base_dir)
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
                'only DESIGN.md, themes/*, tokens/*.dtcg.json, assets/*, and flat component modules may be published: '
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
            validate_style(item.read_text(encoding='utf-8'), relative, base_dir=themes_dir)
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
        names.append(item.name)\
            if True else None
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
    digest = validate_style(style_file.read_text(encoding='utf-8'), base_dir=directory)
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
            digest = validate_style(
                (directory / 'DESIGN.md').read_text(encoding='utf-8'), base_dir=directory)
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
