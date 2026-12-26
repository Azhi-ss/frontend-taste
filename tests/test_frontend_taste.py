import base64
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


inject = load_module('frontend_taste_inject', 'skills/frontend-taste-inject/scripts/inject.py')
publish = load_module('frontend_taste_publish', 'scripts/publish.py')

VALID_STYLE = '''---
version: "alpha"
name: "Test Personal Comic Taste"
description: "Test google-labs-code/design.md compliant specification."
colors:
  primary: "#29243d"
  canvas: "#fff5df"
  highlight: "#ffd166"
typography:
  body-md:
    fontFamily: "Inter, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: "22px"
    letterSpacing: "0px"
    fontFeature: "'lnum' 1, 'tnum' 1"
rounded:
  sm: "10px"
  lg: "18px"
spacing:
  xs: "4px"
  md: "16px"
motion:
  state-change:
    duration: "120ms"
    delay: "0ms"
    timingFunction: "ease-out"
components:
  page-canvas:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: "16px"
  button-primary:
    backgroundColor: "{colors.highlight}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "12px"
---
<!-- frontend-taste:v1 -->
# Test Personal Comic Taste
## Overview
秩序优先，拒绝 AI 塑料感。
## Colors
奶油纸与深紫墨线。
## Typography
现代无衬线等高数字。
## Layout
4px 基线秩序。
## Elevation & Depth
外重内轻矢量硬阴影。
## Shapes
圆角按层级递减。
## Motion & Micro-interaction
短促反馈，保留上下文。
## Voice & Content Strategy
动词加具体对象。
## Components
核心按钮与卡片。
## Do's and Don'ts
守住对比度与单黄防撞。
'''


class CanonicalStyleTests(unittest.TestCase):
    def test_repository_style_is_valid_and_design_md_compliant(self):
        text = (ROOT / 'DESIGN.md').read_text(encoding='utf-8')
        self.assertEqual(
            publish.validate_style(text, base_dir=ROOT),
            hashlib.sha256(text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(text), text)
        for expected in (
            'version: "alpha"',
            'name: "Comic Tactile Paper"',
            'cupertino-tonal',
            'scholarly-atlas',
            'spatial-studio',
            'atelier-blanc',
            'canvas: "#fdf3e1"',
            'highlight: "#f6c445"',
            'playful: "#ee7863"',
            'pop-crimson: "#c4284b"',
            'divider: "#e4d9c8"',
            "'lnum' 1, 'tnum' 1",
            'lining-nums tabular-nums',
            'Kiss-Cut',
            '## Overview',
            '## Colors',
            '## Typography',
            '## Components',
            "## Do's and Don'ts",
            '`@components/comic-panel/comic-panel.html`',
        ):
            self.assertIn(expected, text)
        self.assertNotIn('#f5edff', text)
        self.assertNotIn("fontFamily: \"ui-rounded, 'Arial Rounded MT Bold'", text)
        self.assertLessEqual(len(text.encode('utf-8')), 11500)
        comic_tokens = (ROOT / 'tokens' / 'comic.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(inject.validate_style(comic_tokens, 'tokens/comic.dtcg.json'), comic_tokens)
        self.assertNotIn('Arial Rounded MT Bold', json.loads(comic_tokens)['typography']['fontFamily']['sans']['$value'])

    def test_scholarly_atlas_theme_and_dtcg_tokens_are_valid(self):
        atlas_path = ROOT / 'themes' / 'scholarly-atlas.md'
        atlas_text = atlas_path.read_text(encoding='utf-8')
        self.assertEqual(
            publish.validate_style(atlas_text, 'themes/scholarly-atlas.md', base_dir=ROOT / 'themes'),
            hashlib.sha256(atlas_text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(atlas_text, 'themes/scholarly-atlas.md'), atlas_text)
        self.assertEqual(
            publish.validate_themes(ROOT),
            ['atelier-blanc', 'cupertino-tonal', 'scholarly-atlas', 'spatial-studio'])
        for expected in (
            'version: "alpha"',
            'name: "Scholarly Atlas Archival"',
            'paper: "#f4f1ea"',
            'copper-ink: "#965c39"',
            'Noto Serif SC',
            "'lnum' 1, 'tnum' 1",
            'lining-nums tabular-nums',
            '.ft-atlas-select',
            '30×30px',
            '.ft-atlas-icon-btn',
            '761px–1180px',
            '.ft-atlas-dock-drawer',
            '.ft-evidence-claim',
            '支撑结论',
            '.ft-atlas-reader',
            '.ft-atlas-page-break',
            '.ft-atlas-para-num',
            '.ft-atlas-frag-table',
            '.ft-atlas-trace',
            '.ft-atlas-doc-chip',
            '《文献标题》',
            '## Overview',
            "## Do's and Don'ts",
        ):
            self.assertIn(expected, atlas_text)
        for banned_private in (
            'AI4S Ontology', '行业本体工作台', '钢铁', '铝合金', '磷酸铁锂', 'LFP',
            '一烧', '二烧', '太仆寺旗', '咏欣',
        ):
            self.assertNotIn(banned_private, atlas_text)
        token_text = (ROOT / 'tokens' / 'scholarly-atlas.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(inject.validate_style(token_text, 'tokens/scholarly-atlas.dtcg.json'), token_text)
        token_data = json.loads(token_text)
        self.assertEqual(token_data['dimension']['radius']['stage']['$value'], '17px')
        self.assertEqual(token_data['dimension']['control']['iconButtonSize']['$value'], '30px')
        self.assertEqual(token_data['dimension']['control']['selectOffset']['$value'], '4px')
        self.assertEqual(token_data['dimension']['control']['selectPanelPadding']['$value'], '4px')
        self.assertEqual(token_data['dimension']['control']['selectOptionMinHeight']['$value'], '28px')
        self.assertEqual(token_data['dimension']['layout']['dockDrawerMinViewport']['$value'], '761px')
        self.assertEqual(token_data['dimension']['layout']['dockDrawerMaxViewport']['$value'], '1180px')
        self.assertNotIn('Georgia', token_data['typography']['fontFamily']['numeral']['$value'])

    def test_cupertino_tonal_theme_and_dtcg_tokens_are_valid(self):
        clean_path = ROOT / 'themes' / 'cupertino-tonal.md'
        clean_text = clean_path.read_text(encoding='utf-8')
        self.assertEqual(
            publish.validate_style(clean_text, 'themes/cupertino-tonal.md', base_dir=ROOT / 'themes'),
            hashlib.sha256(clean_text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(clean_text, 'themes/cupertino-tonal.md'), clean_text)
        for expected in (
            'version: "alpha"',
            'name: "Cupertino Tonal Briefing"',
            'canvas: "#f4f6f9"',
            'subtle: "#f1f4f8"',
            'secondary: "#475467"',
            'disabled: "#525f71"',
            'baseline-row: "#f5f7fb"',
            'charcoal: "#18181b"',
            'charcoal-border: "#27272a"',
            'section-hairline: "#cbd5e1"',
            'neutral-indicator: "#64748b"',
            'beacon-fact: "#047857"',
            'beacon-assume: "#b45309"',
            'error: "#b91c1c"',
            'accent: "#0071e3"',
            'numeral-md:',
            "'lnum' 1, 'tnum' 1",
            'lining-nums tabular-nums',
            '[data-surface]',
            'preserveAspectRatio="none"',
            '无框单通道几何光学微标',
            'strong, b, th { font-weight: 600; }',
            '5.37:1',
            '3.0:1',
            '## Overview',
        ):
            self.assertIn(expected, clean_text)
        for banned_candy in ('#ecfdf5', '#fff5e5', '#ffefee', '#d97706', '#94a3b8'):
            self.assertNotIn(banned_candy, clean_text)
        parsed_clean = publish.parse_design_frontmatter(clean_text[4:].split('\n---\n', 1)[0])
        clean_font_sizes = {v['fontSize'] for v in parsed_clean['typography'].values()}
        self.assertEqual(clean_font_sizes, {'22px', '16px', '13.5px', '12.5px', '11px'})
        self.assertEqual(parsed_clean['rounded']['full'], '999px')
        self.assertEqual(parsed_clean['rounded']['bar'], '2px')
        self.assertEqual(parsed_clean['components']['segmented-track']['padding'], '2px')
        self.assertEqual(parsed_clean['components']['button-primary']['height'], '36px')

        token_text = (ROOT / 'tokens' / 'cupertino-tonal.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(
            inject.validate_style(token_text, 'tokens/cupertino-tonal.dtcg.json'), token_text)
        token_data = json.loads(token_text)
        self.assertEqual(token_data['color']['surface']['charcoal']['$value'], '#18181b')
        self.assertEqual(token_data['color']['surface']['subtle']['$value'], '#f1f4f8')
        self.assertEqual(token_data['color']['ink']['secondary']['$value'], '#475467')
        self.assertEqual(token_data['color']['ink']['muted']['$value'], '#525f71')
        self.assertEqual(token_data['color']['ink']['disabled']['$value'], '#525f71')
        self.assertEqual(token_data['color']['border']['sectionHairline']['$value'], '#cbd5e1')
        self.assertEqual(token_data['color']['status']['beaconFactDot']['$value'], '#047857')
        self.assertEqual(token_data['color']['status']['beaconAssumeRing']['$value'], '#b45309')
        self.assertEqual(token_data['color']['status']['beaconRiskDiamond']['$value'], '#b91c1c')
        self.assertEqual(token_data['color']['status']['neutralIndicator']['$value'], '#64748b')
        self.assertEqual(token_data['typography']['weightCeiling']['$value'], 600)
        self.assertEqual(
            {v['$value'] for v in token_data['typography']['scale'].values()},
            {'22px', '16px', '13.5px', '12.5px', '11px'},
        )
        self.assertEqual(token_data['dimension']['radius']['panel']['$value'], '12px')
        self.assertEqual(token_data['dimension']['radius']['pill']['$value'], '999px')
        self.assertEqual(token_data['dimension']['radius']['bar']['$value'], '2px')
        self.assertIn('numeral', token_data['typography']['fontFamily'])

        # Single-source YAML <-> CSS <-> DTCG parity & WCAG 2.1 SC 1.4.11 >= 3.0:1 non-text gate
        tonal_css = (ROOT / 'components' / 'tonal-panel' / 'tonal-panel.css').read_text(encoding='utf-8')
        css_vars = dict(re.findall(r'(--design-[a-z0-9-]+):\s*([^;]+);', tonal_css))
        yaml_to_css = {
            'primary': '--design-text-primary',
            'secondary': '--design-text-secondary',
            'disabled': '--design-text-disabled',
            'on-accent': '--design-text-on-accent',
        }
        for yaml_key, yaml_val in parsed_clean['colors'].items():
            css_key = yaml_to_css.get(yaml_key, f'--design-{yaml_key}')
            self.assertEqual(css_vars.get(css_key), yaml_val, f'YAML/CSS drift on {yaml_key}')

        # Ensure zero hardcoded #hex literals exist in CSS declarations outside the root :where(...) token block
        after_root_tokens = re.sub(
            r'/\*.*?\*/',
            '',
            tonal_css.split('--_divider-color: var(--design-divider);\n}', 1)[1],
            flags=re.DOTALL,
        )
        self.assertEqual(re.findall(r'#[0-9a-fA-F]{3,8}\b', after_root_tokens), [])

        # Verify SC 1.4.11 >= 3.0:1 non-text contrast across #ffffff, #f1f4f8, and #e6ebf2
        for bg_hex in ('#ffffff', '#f1f4f8', '#e6ebf2'):
            bg_rgba = publish._parse_srgb(bg_hex, 'bg')
            for fg_hex in ('#047857', '#b45309', '#b91c1c', '#64748b'):
                ratio = publish.contrast_ratio(bg_rgba, publish._parse_srgb(fg_hex, 'fg'))
                self.assertGreaterEqual(ratio, 3.0, f'{fg_hex} on {bg_hex} = {ratio:.2f}:1 < 3.0:1')
        for bg_hex in ('#ffffff', '#f1f4f8', '#eef4fd', '#e6ebf2'):
            ratio = publish.contrast_ratio(
                publish._parse_srgb(bg_hex, 'bg'),
                publish._parse_srgb('#525f71', 'disabled'),
            )
            self.assertGreaterEqual(ratio, 5.37, f'#525f71 on {bg_hex} = {ratio:.2f}:1 < 5.37:1')

    def test_spatial_studio_theme_and_dtcg_tokens_are_valid(self):
        studio_path = ROOT / 'themes' / 'spatial-studio.md'
        studio_text = studio_path.read_text(encoding='utf-8')
        self.assertEqual(
            publish.validate_style(studio_text, 'themes/spatial-studio.md', base_dir=ROOT / 'themes'),
            hashlib.sha256(studio_text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(studio_text, 'themes/spatial-studio.md'), studio_text)
        for expected in (
            'version: "alpha"',
            'name: "Spatial Studio R&D"',
            'shell: "#F7FAFE"',
            'workspace: "#FFFFFF"',
            'halo-hover: "#F2F3F5"',
            'ice-pill: "#F8F9FF"',
            'indigo: "#3C49DD"',
            'verified-ink: "#008022"',
            'omnibox: "20px"',
            'halo: "18px"',
            'workspace: "16px"',
            'card: "12px"',
            "'lnum' 1, 'tnum' 1",
            'lining-nums tabular-nums',
            '## Overview',
        ):
            self.assertIn(expected, studio_text)
        token_text = (ROOT / 'tokens' / 'spatial-studio.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(
            inject.validate_style(token_text, 'tokens/spatial-studio.dtcg.json'), token_text)
        token_data = json.loads(token_text)
        self.assertEqual(token_data['color']['surface']['shell']['$value'], '#F7FAFE')
        self.assertEqual(token_data['color']['brand']['indigo']['$value'], '#3C49DD')
        self.assertEqual(token_data['dimension']['radius']['halo']['$value'], '18px')

    def test_atelier_blanc_kinetic_theme_and_dtcg_tokens_are_valid(self):
        blanc_path = ROOT / 'themes' / 'atelier-blanc.md'
        blanc_text = blanc_path.read_text(encoding='utf-8')
        self.assertEqual(
            publish.validate_style(blanc_text, 'themes/atelier-blanc.md', base_dir=ROOT / 'themes'),
            hashlib.sha256(blanc_text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(blanc_text, 'themes/atelier-blanc.md'), blanc_text)
        for expected in (
            'version: "alpha"',
            'name: "Atelier Blanc Kinetic"',
            'primary: "#111318"',
            'canvas: "#FCFDFF"',
            'zenith: "#EAEFF7"',
            'champagne-ink: "#7A583B"',
            'sharp: "0px"',
            "'lnum' 1, 'tnum' 1",
            'lining-nums tabular-nums',
            'World-as-Interface',
            'uExplode',
            '3D → 2D',
            'Curl-Vortex',
            'a = -k(x - target) - c·v',
            '.ft-blanc-drawer',
            '.ft-blanc-pill',
            '.ft-blanc-vernier',
            '.ft-blanc-timeline',
            '.ft-blanc-spectrum-head',
            '.ft-blanc-telemetry-strip',
            '零文字漂移',
            'devicePixelRatio',
            'setTransform',
            '三段式',
        ):
            self.assertIn(expected, blanc_text)
        token_text = (ROOT / 'tokens' / 'atelier-blanc.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(
            inject.validate_style(token_text, 'tokens/atelier-blanc.dtcg.json'), token_text)
        token_data = json.loads(token_text)
        self.assertEqual(token_data['color']['surface']['canvas']['$value'], '#FCFDFF')
        self.assertEqual(token_data['dimension']['radius']['sharp']['$value'], '0px')
        self.assertEqual(token_data['dimension']['instrument']['headerBand']['$value'], '32px')
        self.assertEqual(token_data['kinetic']['spring']['stiffness']['$value'], 180)
        self.assertEqual(token_data['kinetic']['dprCap']['$value'], 2.5)
        self.assertEqual(token_data['kinetic']['tilt']['maxDegrees']['$value'], 0)

    def test_design_md_linter_catches_spec_violations(self):
        # 1. Missing required section
        with self.assertRaisesRegex(publish.PublishError, 'sections'):
            publish.validate_style(VALID_STYLE.replace('## Shapes', '## CustomExtra'))
        # 2. Out-of-order canonical sections
        swapped = VALID_STYLE.replace(
            '## Colors\n奶油纸与深紫墨线。\n## Typography\n现代无衬线等高数字。',
            '## Typography\n现代无衬线等高数字。\n## Colors\n奶油纸与深紫墨线。',
        )
        with self.assertRaisesRegex(publish.PublishError, 'out of canonical'):
            publish.validate_style(swapped)
        # 3. Duplicate section heading
        with self.assertRaisesRegex(publish.PublishError, 'duplicate ## section'):
            publish.validate_style(VALID_STYLE + '\n## Colors\n重复。\n')
        # 4. Broken token reference in components
        with self.assertRaisesRegex(publish.PublishError, 'broken token reference'):
            publish.validate_style(VALID_STYLE.replace('{colors.highlight}', '{colors.missing}'))
        # 5. WCAG AA contrast failure (< 4.5:1: white text on #ffd166 yellow)
        low_contrast = VALID_STYLE.replace(
            '  button-primary:\n    backgroundColor: "{colors.highlight}"\n    textColor: "{colors.primary}"',
            '  button-primary:\n    backgroundColor: "{colors.highlight}"\n    textColor: "#ffffff"',
        )
        with self.assertRaisesRegex(publish.PublishError, 'WCAG AA contrast'):
            publish.validate_style(low_contrast)
        # 6. Orphaned color token never referenced in components
        orphaned = VALID_STYLE.replace(
            '  highlight: "#ffd166"',
            '  highlight: "#ffd166"\n  unused-pink: "#ff8fa3"',
        )
        with self.assertRaisesRegex(publish.PublishError, 'orphaned color tokens'):
            publish.validate_style(orphaned)
        # 7. Unsupported component property
        bad_prop = VALID_STYLE.replace('    padding: "12px"', '    borderColor: "#29243d"')
        with self.assertRaisesRegex(publish.PublishError, 'unsupported properties'):
            publish.validate_style(bad_prop)

    def test_missing_frontmatter_fails(self):
        with self.assertRaisesRegex(publish.PublishError, 'front matter'):
            publish.validate_style(VALID_STYLE[VALID_STYLE.index('<!--'):])

    def test_machine_path_fails(self):
        with self.assertRaises(publish.PublishError):
            publish.validate_style(VALID_STYLE + '\n/Users/example/private-project\n')

    def test_credential_fails(self):
        with self.assertRaises(publish.PublishError):
            publish.validate_style(VALID_STYLE + '\n-----BEGIN ' + 'PRIVATE KEY-----\n')

    def test_publish_requires_explicit_diff_review(self):
        with self.assertRaisesRegex(publish.PublishError, '--reviewed'):
            publish.publish(Path('/not-used'), 'Azhi-ss/frontend-taste', 'test', False)


class InjectTests(unittest.TestCase):
    def fake_gh(self, directory, text):
        content = base64.b64encode(text.encode()).decode()
        executable = Path(directory) / 'gh'
        executable.write_text(
            '#!/usr/bin/env python3\nimport json\nprint(json.dumps({'
            '"type":"file","encoding":"base64","sha":"blob123",'
            '"content":' + repr(content) + '}))\n', encoding='utf-8')
        executable.chmod(0o755)
        return executable

    def test_live_fetch_decodes_and_records_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            gh = self.fake_gh(directory, VALID_STYLE)
            with mock.patch.dict(os.environ, {'GH_CLI': str(gh)}):
                text, metadata = inject.fetch_live('Azhi-ss/frontend-taste', 'DESIGN.md', 'main')
            self.assertEqual(text, VALID_STYLE)
            self.assertEqual(metadata['content_sha256'], hashlib.sha256(VALID_STYLE.encode()).hexdigest())
            self.assertIn('source_status=live', inject.render(text, metadata, 'live'))

    def test_live_fetch_accepts_component_module(self):
        with tempfile.TemporaryDirectory() as directory:
            gh = self.fake_gh(directory, '.ft-bubble { color: CanvasText; }')
            with mock.patch.dict(os.environ, {'GH_CLI': str(gh)}):
                text, metadata = inject.fetch_live(
                    'Azhi-ss/frontend-taste', 'components/bubble/bubble.css', 'main')
            self.assertEqual(text, '.ft-bubble { color: CanvasText; }')
            self.assertEqual(metadata['path'], 'components/bubble/bubble.css')
        readme_text = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertEqual(inject.validate_style(readme_text, 'README.md'), readme_text)

    def test_write_design_md_emits_standalone_valid_project_file_and_guards_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            empty_cache = Path(directory) / 'cache'
            project_dir = Path(directory) / 'my-new-app'
            project_dir.mkdir()
            for theme_key, expected_token in (
                ('comic', '#f6c445'),
                ('clean', '#0071e3'),
                ('atlas', '#296b68'),
                ('studio', '#3C49DD'),
                ('blanc', '#111318'),
            ):
                target_file = project_dir / 'DESIGN.md'
                stdout = io.StringIO()
                with mock.patch.dict(os.environ, {'GH_CLI': '/nonexistent/gh'}), \
                     mock.patch('sys.stdout', stdout):
                    args = [
                        '--theme', theme_key,
                        '--write-design-md', str(project_dir),
                        '--project-name', f'App-{theme_key}',
                        '--cache-dir', str(empty_cache),
                        '--local-dir', str(ROOT),
                    ]
                    if target_file.exists():
                        args.append('--force')
                    code = inject.main(args)
                self.assertEqual(code, 0)
                emitted = target_file.read_text(encoding='utf-8')
                self.assertIn(f'name: "App-{theme_key}"', emitted)
                self.assertIn(f'# App-{theme_key} · Design System', emitted)
                self.assertIn(expected_token, emitted)
                self.assertNotIn('`@components/', emitted)
                self.assertNotIn('`components/', emitted)
                self.assertNotIn('`themes/', emitted)
                self.assertNotIn('`tokens/', emitted)
                # Standalone DESIGN.md in an empty project dir must pass full spec validation!
                publish.validate_style(emitted, 'DESIGN.md', base_dir=project_dir)

            # Without --force, existing project DESIGN.md is protected from accidental overwrite
            stderr = io.StringIO()
            with mock.patch.dict(os.environ, {'GH_CLI': '/nonexistent/gh'}), \
                 mock.patch('sys.stderr', stderr):
                code = inject.main([
                    '--theme', 'comic',
                    '--write-design-md', str(project_dir),
                    '--cache-dir', str(empty_cache),
                    '--local-dir', str(ROOT),
                ])
            self.assertEqual(code, 1)
            self.assertIn('already exists', stderr.getvalue())

    def test_empty_component_payload_fails(self):
        with self.assertRaisesRegex(inject.TasteError, 'is empty'):
            inject.validate_style('', 'components/bubble/bubble.css')

    def test_invalid_remote_style_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            gh = self.fake_gh(directory, '# wrong file')
            with mock.patch.dict(os.environ, {'GH_CLI': str(gh)}):
                with self.assertRaises(inject.TasteError):
                    inject.fetch_live('Azhi-ss/frontend-taste', 'DESIGN.md', 'main')

    def test_cache_tamper_fails_negative_case(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            metadata = {
                'repository': 'Azhi-ss/frontend-taste', 'path': 'DESIGN.md', 'ref': 'main',
                'git_blob_sha': 'blob123',
                'content_sha256': hashlib.sha256(VALID_STYLE.encode()).hexdigest(),
            }
            inject.save_cache(root, VALID_STYLE, metadata)
            style_file, _ = inject.cache_files(root, metadata['repository'], 'DESIGN.md', 'main')
            style_file.write_text(VALID_STYLE + 'tampered', encoding='utf-8')
            with self.assertRaisesRegex(inject.TasteError, 'hash'):
                inject.load_cache(root, metadata['repository'], 'DESIGN.md', 'main')

    def test_offline_falls_back_to_local_workspace_only_on_cache_miss(self):
        with tempfile.TemporaryDirectory() as directory:
            empty_cache = Path(directory) / 'cache'
            local_ws = Path(directory) / 'workspace'
            local_ws.mkdir()
            (local_ws / 'DESIGN.md').write_text(VALID_STYLE, encoding='utf-8')
            stdout = io.StringIO()
            with mock.patch.dict(os.environ, {'GH_CLI': '/nonexistent/gh'}), \
                 mock.patch('sys.stdout', stdout):
                code = inject.main([
                    '--cache-dir', str(empty_cache),
                    '--local-dir', str(local_ws),
                ])
            self.assertEqual(code, 0)
            output = stdout.getvalue()
            self.assertIn('source_status=local_workspace', output)
            self.assertIn(VALID_STYLE, output)

    def test_tampered_cache_is_not_bypassed_by_local_workspace(self):
        with tempfile.TemporaryDirectory() as directory:
            cache_dir = Path(directory) / 'cache'
            local_ws = Path(directory) / 'workspace'
            local_ws.mkdir()
            (local_ws / 'DESIGN.md').write_text(VALID_STYLE, encoding='utf-8')
            metadata = {
                'repository': 'Azhi-ss/frontend-taste', 'path': 'DESIGN.md', 'ref': 'main',
                'git_blob_sha': 'blob123',
                'content_sha256': hashlib.sha256(VALID_STYLE.encode()).hexdigest(),
            }
            inject.save_cache(cache_dir, VALID_STYLE, metadata)
            style_file, _ = inject.cache_files(cache_dir, metadata['repository'], 'DESIGN.md', 'main')
            style_file.write_text(VALID_STYLE + 'tampered', encoding='utf-8')
            stderr = io.StringIO()
            with mock.patch.dict(os.environ, {'GH_CLI': '/nonexistent/gh'}), \
                 mock.patch('sys.stderr', stderr):
                code = inject.main([
                    '--cache-dir', str(cache_dir),
                    '--local-dir', str(local_ws),
                ])
            self.assertEqual(code, 1)
            self.assertIn('hash', stderr.getvalue())

    def test_theme_flag_routes_across_all_five_themes_and_guards_conflicts(self):
        self.assertEqual(inject.resolve_target_path(None, 'comic'), 'DESIGN.md')
        self.assertEqual(inject.resolve_target_path(None, 'atlas'), 'themes/scholarly-atlas.md')
        self.assertEqual(inject.resolve_target_path(None, 'scholarly-atlas'), 'themes/scholarly-atlas.md')
        self.assertEqual(inject.resolve_target_path(None, 'clean'), 'themes/cupertino-tonal.md')
        self.assertEqual(inject.resolve_target_path(None, 'cupertino'), 'themes/cupertino-tonal.md')
        self.assertEqual(inject.resolve_target_path(None, 'cupertino-tonal'), 'themes/cupertino-tonal.md')
        self.assertEqual(inject.resolve_target_path(None, 'studio'), 'themes/spatial-studio.md')
        self.assertEqual(inject.resolve_target_path(None, 'spatial'), 'themes/spatial-studio.md')
        self.assertEqual(inject.resolve_target_path(None, 'bohrium'), 'themes/spatial-studio.md')
        self.assertEqual(inject.resolve_target_path(None, 'spatial-studio'), 'themes/spatial-studio.md')
        self.assertEqual(inject.resolve_target_path(None, 'blanc'), 'themes/atelier-blanc.md')
        self.assertEqual(inject.resolve_target_path(None, 'couture'), 'themes/atelier-blanc.md')
        self.assertEqual(inject.resolve_target_path(None, 'kinetic'), 'themes/atelier-blanc.md')
        self.assertEqual(inject.resolve_target_path(None, 'atelier-blanc'), 'themes/atelier-blanc.md')
        with self.assertRaisesRegex(inject.TasteError, 'unknown theme'):
            inject.resolve_target_path(None, 'cyberpunk')
        with self.assertRaisesRegex(inject.TasteError, 'conflicting --path'):
            inject.resolve_target_path('DESIGN.md', 'blanc')
        with tempfile.TemporaryDirectory() as directory:
            empty_cache = Path(directory) / 'cache'
            stdout = io.StringIO()
            with mock.patch.dict(os.environ, {'GH_CLI': '/nonexistent/gh'}), mock.patch('sys.stdout', stdout):
                code = inject.main(['--theme', 'blanc', '--cache-dir', str(empty_cache), '--local-dir', str(ROOT)])
            self.assertEqual(code, 0)
            self.assertIn('path=themes/atelier-blanc.md', stdout.getvalue())
            self.assertIn('Atelier Blanc Kinetic', stdout.getvalue())

    def test_unsafe_repository_and_path_fail(self):
        for value in ('../evil', './evil', 'owner/..', 'owner/.', 'missing-slash'):
            with self.subTest(value=value), self.assertRaises(inject.TasteError):
                inject.valid_repo(value)
        with self.assertRaises(inject.TasteError):
            inject.valid_path('../DESIGN.md')


class ComponentTests(unittest.TestCase):
    def test_porcelain_status_preserves_xy_columns_and_renames(self):
        status = (
            ' M DESIGN.md\x00'
            ' A components/bubble/bubble.css\x00'
            '?? components/new/\x00'
            'R  components/tag/tag.css\x00components/pill/pill.css\x00'
        )
        self.assertEqual(publish.status_paths(status), [
            'DESIGN.md',
            'components/bubble/bubble.css',
            'components/new/',
            'components/tag/tag.css',
            'components/pill/pill.css',
        ])

    def make_module(self, root):
        module = root / 'components' / 'bubble'
        module.mkdir(parents=True)
        (root / 'components' / 'README.md').write_text(
            '# Modules\n[Bubble](bubble/)\n', encoding='utf-8')
        (module / 'README.md').write_text(
            '# Bubble\n## 使用场景\n消息。\n## 设计 Tokens\n语义变量。\n'
            '## 可访问性\n原生语义。\n## 参考实现\n见 CSS。\n', encoding='utf-8')
        (module / 'bubble.css').write_text('.bubble { color: CanvasText; }\n', encoding='utf-8')
        return module

    def test_repository_components_are_valid(self):
        self.assertEqual(
            publish.validate_components(ROOT),
            [
                'blanc-panel', 'bubble', 'comic-panel', 'evidence-card',
                'spatial-panel', 'tonal-panel', 'tree-card',
            ])
        bubble_css = (ROOT / 'components' / 'bubble' / 'bubble.css').read_text(encoding='utf-8')
        self.assertNotIn('filter: drop-shadow', bubble_css)
        self.assertNotIn('Arial Rounded MT Bold', bubble_css)
        self.assertIn('.ft-bubble__speaker', bubble_css)

        comic_panel_css = (ROOT / 'components' / 'comic-panel' / 'comic-panel.css').read_text(encoding='utf-8')
        self.assertNotIn('Arial Rounded MT Bold', comic_panel_css)
        self.assertIn('translate(1px, 1px)', comic_panel_css)
        self.assertIn('.ft-comic-narrator', comic_panel_css)
        self.assertIn('.ft-comic-frame[data-hatch="true"]::after', comic_panel_css)
        self.assertIn('z-index: -2', comic_panel_css)
        self.assertIn('.ft-comic-drawer', comic_panel_css)
        self.assertIn('.ft-comic-pill', comic_panel_css)
        self.assertIn('.ft-comic-delta', comic_panel_css)
        self.assertIn('.ft-comic-timeline', comic_panel_css)
        self.assertIn('.ft-comic-unit', comic_panel_css)

        tonal_css = (ROOT / 'components' / 'tonal-panel' / 'tonal-panel.css').read_text(encoding='utf-8')
        tonal_html = (ROOT / 'components' / 'tonal-panel' / 'tonal-panel.html').read_text(encoding='utf-8')
        self.assertIn('[data-surface="recessed"]', tonal_css)
        self.assertIn('--design-subtle: #f1f4f8;', tonal_css)
        self.assertIn('--design-text-disabled: #525f71;', tonal_css)
        self.assertIn('--design-neutral-indicator: #64748b;', tonal_css)
        self.assertIn('--design-beacon-fact: #047857;', tonal_css)
        self.assertIn('--design-beacon-assume: #b45309;', tonal_css)
        self.assertIn('rotate(45deg)', tonal_css)
        self.assertIn('--_surface-bg:', tonal_css)
        self.assertIn('.ft-tonal-sec-meta', tonal_css)
        self.assertIn('.ft-tonal-baseline-row', tonal_css)
        self.assertIn('.ft-tonal-drawer', tonal_css)
        self.assertIn('.ft-tonal-pill', tonal_css)
        self.assertIn('.ft-tonal-ab', tonal_css)
        self.assertIn('.ft-tonal-timeline', tonal_css)
        self.assertIn('(hover: hover) and (pointer: fine)', tonal_css)
        self.assertNotIn('border-left: 2.5px', tonal_css)
        self.assertNotIn('#ecfdf5', tonal_css)
        self.assertNotIn('#94a3b8', tonal_css)
        self.assertNotIn('#d97706', tonal_css)
        self.assertNotIn('style="', tonal_html)

        tree_css = (ROOT / 'components' / 'tree-card' / 'tree-card.css').read_text(encoding='utf-8')
        tree_html = (ROOT / 'components' / 'tree-card' / 'tree-card.html').read_text(encoding='utf-8')
        evidence_css = (ROOT / 'components' / 'evidence-card' / 'evidence-card.css').read_text(encoding='utf-8')
        evidence_html = (ROOT / 'components' / 'evidence-card' / 'evidence-card.html').read_text(encoding='utf-8')
        self.assertNotIn('overflow: hidden', tree_css)
        self.assertNotIn('Georgia', tree_css)
        self.assertNotIn('Georgia', evidence_css)
        self.assertIn('.ft-edge-converge', tree_css)
        self.assertIn('.ft-atlas-select', tree_css)
        self.assertIn('.ft-atlas-select__menu', tree_css)
        self.assertIn('.ft-atlas-icon-btn', tree_css)
        self.assertIn('.ft-atlas-dock-drawer', tree_css)
        self.assertIn('@media (min-width: 761px) and (max-width: 1180px)', tree_css)
        self.assertIn('ft-atlas-select__menu', tree_html)
        self.assertIn('ft-atlas-icon-btn', tree_html)
        self.assertIn('ft-atlas-dock-drawer', tree_html)
        self.assertIn('.ft-source-tag', evidence_css)
        self.assertIn('.ft-evidence-claim', evidence_css)
        self.assertIn('.ft-atlas-reader', evidence_css)
        self.assertIn('.ft-atlas-page-break', evidence_css)
        self.assertIn('.ft-atlas-para-num', evidence_css)
        self.assertIn('.ft-atlas-frag-table', evidence_css)
        self.assertIn('.ft-atlas-trace', evidence_css)
        self.assertIn('.ft-atlas-doc-chip', evidence_css)
        self.assertIn('.ft-atlas-drawer', evidence_css)
        self.assertIn('.ft-atlas-pill', evidence_css)
        self.assertIn('.ft-atlas-ab', evidence_css)
        self.assertIn('.ft-atlas-timeline', evidence_css)
        self.assertIn('ft-evidence-claim', evidence_html)
        self.assertIn('ft-atlas-reader', evidence_html)
        self.assertIn('ft-atlas-frag-table', evidence_html)
        self.assertIn('ft-atlas-trace', evidence_html)
        self.assertIn('ft-atlas-doc-chip', evidence_html)
        self.assertNotIn('style="', evidence_html)
        for atlas_blob in (tree_css, tree_html, evidence_css, evidence_html):
            for banned_private in (
                'AI4S Ontology', '行业本体工作台', '钢铁', '铝合金', '磷酸铁锂', 'LFP',
                '一烧', '二烧', '太仆寺旗', '咏欣',
            ):
                self.assertNotIn(banned_private, atlas_blob)

        spatial_css = (ROOT / 'components' / 'spatial-panel' / 'spatial-panel.css').read_text(encoding='utf-8')
        spatial_html = (ROOT / 'components' / 'spatial-panel' / 'spatial-panel.html').read_text(encoding='utf-8')
        self.assertNotIn('Georgia', spatial_css)
        self.assertNotIn('Merriweather', spatial_css)
        self.assertIn('.ft-omnibox', spatial_css)
        self.assertIn('.ft-hero-center::before', spatial_css)
        self.assertIn('.ft-spatial-app[data-collapsed="true"] .ft-rail-brand__name', spatial_css)
        self.assertIn('.ft-spatial-app:has(.ft-rail-collapse__toggle:checked)', spatial_css)
        self.assertIn('.ft-specimen-block:target .ft-spatial-table-wrap', spatial_css)
        self.assertIn('border: 6px solid transparent', spatial_css)
        self.assertIn('.ft-verified-ink', spatial_css)
        self.assertIn('.ft-spatial-drawer', spatial_css)
        self.assertIn('.ft-spatial-pill', spatial_css)
        self.assertIn('.ft-spatial-ab', spatial_css)
        self.assertIn('.ft-spatial-timeline', spatial_css)
        self.assertIn('lining-nums tabular-nums', spatial_css)
        self.assertIn('href="#matrix-specimen"', spatial_html)
        self.assertIn('href="#verify-specimen"', spatial_html)
        self.assertIn('class="ft-specimen-note"', spatial_html)

        blanc_css = (ROOT / 'components' / 'blanc-panel' / 'blanc-panel.css').read_text(encoding='utf-8')
        blanc_html = (ROOT / 'components' / 'blanc-panel' / 'blanc-panel.html').read_text(encoding='utf-8')
        self.assertIn('.ft-blanc-plinth', blanc_css)
        self.assertIn('.ft-blanc-vitrine', blanc_css)
        self.assertIn('.ft-blanc-tile', blanc_css)
        self.assertIn('.ft-blanc-spectrum', blanc_css)
        self.assertIn('.ft-blanc-spectrum-head', blanc_css)
        self.assertIn('.ft-blanc-spectrum-mean', blanc_css)
        self.assertIn('.ft-blanc-canvas-wrap', blanc_css)
        self.assertIn('.ft-blanc-telemetry-strip', blanc_css)
        self.assertIn('.ft-blanc-drawer', blanc_css)
        self.assertIn('.ft-blanc-pill', blanc_css)
        self.assertIn('.ft-blanc-vernier', blanc_css)
        self.assertIn('.ft-blanc-timeline', blanc_css)
        self.assertIn('lining-nums tabular-nums', blanc_css)
        self.assertIn('(hover: hover) and (pointer: fine)', blanc_css)
        self.assertIn('ft-blanc-spectrum-head', blanc_html)
        self.assertIn('ft-blanc-telemetry-strip', blanc_html)
        self.assertNotIn('style="', blanc_html)

        for token_file in sorted((ROOT / 'tokens').glob('*.dtcg.json')):
            parsed = json.loads(token_file.read_text(encoding='utf-8'))
            numeral_stack = parsed['typography']['fontFamily']['numeral']['$value']
            self.assertNotIn('Georgia', numeral_stack)
            self.assertNotIn('Merriweather', numeral_stack)

        for readme_file in sorted((ROOT / 'components').glob('*/README.md')):
            readme_text = readme_file.read_text(encoding='utf-8')
            self.assertIn('静态样式样张', readme_text, f'missing static specimen label in {readme_file}')
            self.assertNotIn('等宽衬线数字', readme_text)

        for html_file in sorted((ROOT / 'components').glob('*/*.html')):
            html_text = html_file.read_text(encoding='utf-8')
            self.assertIn('role="note"', html_text, f'missing specimen note in {html_file.name}')
            self.assertNotIn('<script', html_text.lower(), f'unexpected <script> in {html_file.name}')
            self.assertNotIn('style="', html_text, f'unexpected inline style in {html_file.name}')

    def test_ds_store_is_ignored_during_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            module = self.make_module(root)
            (root / 'themes').mkdir()
            (root / 'themes' / 'README.md').write_text('# Themes\n', encoding='utf-8')
            (root / 'tokens').mkdir()
            for folder in (root / 'themes', root / 'tokens', root / 'components', module):
                (folder / '.DS_Store').write_bytes(b'\x00\x00\x00\x01Bud1')
            self.assertEqual(publish.validate_themes(root), [])
            self.assertEqual(publish.validate_components(root), ['bubble'])

    def test_missing_component_readme_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            module = self.make_module(Path(directory))
            (module / 'README.md').unlink()
            with self.assertRaisesRegex(publish.PublishError, 'requires README'):
                publish.validate_components(Path(directory))

    def test_component_missing_from_index_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_module(root)
            (root / 'components' / 'README.md').write_text('# Empty index\n', encoding='utf-8')
            with self.assertRaisesRegex(publish.PublishError, 'missing from'):
                publish.validate_components(root)

    def test_component_rejects_credential(self):
        with tempfile.TemporaryDirectory() as directory:
            module = self.make_module(Path(directory))
            with (module / 'bubble.css').open('a', encoding='utf-8') as handle:
                handle.write('-----BEGIN ' + 'PRIVATE KEY-----\n')
            with self.assertRaisesRegex(publish.PublishError, 'credential'):
                publish.validate_components(Path(directory))

    def test_component_rejects_outside_and_unsafe_paths(self):
        self.assertEqual(
            publish.validate_assets(ROOT),
            [
                'hero-desk.jpg', 'status-card.svg', 'stickers-strip.jpg',
                'theme-atlas.svg', 'theme-blanc.svg', 'theme-clean.svg',
                'theme-comic.svg', 'theme-studio.svg',
            ])
        self.assertEqual(publish.component_modules([
            'DESIGN.md', 'README.md', 'themes/README.md', 'themes/atelier-blanc.md',
            'tokens/atelier-blanc.dtcg.json', 'assets/hero-desk.jpg', 'assets/theme-blanc.svg',
            'components/blanc-panel/blanc-panel.css',
            'skills/frontend-taste-inject/SKILL.md', 'tests/test_frontend_taste.py',
        ]), ['blanc-panel'])
        for value in ('src/demo.js', 'components/Bad/demo.css',
                      'components/bubble/nested/demo.css', 'components/bubble/demo.py',
                      'themes/Bad.md', 'tokens/bad.py', 'assets/Bad.svg', 'assets/sub/a.svg'):
            with self.subTest(value=value), self.assertRaises(publish.PublishError):
                publish.component_modules([value])


class PackagingTests(unittest.TestCase):
    def test_remote_identity_matching(self):
        self.assertTrue(publish.repo_matches(
            'https://github.com/Azhi-ss/frontend-taste.git', 'Azhi-ss/frontend-taste'))
        self.assertTrue(publish.repo_matches(
            'git@github.com:Azhi-ss/frontend-taste.git', 'Azhi-ss/frontend-taste'))
        self.assertFalse(publish.repo_matches(
            'https://github.com/other/repository.git', 'Azhi-ss/frontend-taste'))

    def test_skill_names_and_scripts_exist(self):
        self.assertTrue((ROOT / 'scripts' / 'publish.py').is_file())
        self.assertFalse((ROOT / 'skills' / 'frontend-taste-publish').exists())
        skill_dirs = [p.name for p in (ROOT / 'skills').iterdir() if p.is_dir()]
        self.assertEqual(skill_dirs, ['frontend-taste-inject'])
        skill_dir = ROOT / 'skills' / 'frontend-taste-inject'
        text = (skill_dir / 'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(text.startswith('---\nname: frontend-taste-inject\n'))
        self.assertIn('description:', text.split('---', 2)[1])
        self.assertTrue((skill_dir / 'scripts' / 'inject.py').is_file())
        self.assertLessEqual(len(text.encode('utf-8')), 4600)
        self.assertIn('scholarly-atlas', text)
        self.assertIn('.ft-atlas-select', text)
        self.assertIn('761–1180px', text)
        self.assertIn('spatial-studio', text)
        self.assertIn('atelier-blanc', text)
        self.assertIn('--write-design-md', text)
        self.assertIn('scripts/publish.py', text)


if __name__ == '__main__':
    unittest.main()
