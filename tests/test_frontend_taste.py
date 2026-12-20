import base64
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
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
publish = load_module('frontend_taste_publish', 'skills/frontend-taste-publish/scripts/publish.py')

VALID_STYLE = '''---
version: "2.0"
name: "Test Personal Comic Taste"
slug: "test-comic-taste"
tags: [personal-taste, comic]
colors: {canvas: "#fff5df"}
typography: {body: "14px/22px/400"}
radius: {panel: "18px"}
motion: {fast: "120ms"}
---
<!-- frontend-taste:v1 -->
# 我的前端审美与 Comic 风格
## 个人审美底座
秩序优先，拒绝 AI 塑料感。
## Comic 风格主题
奶油纸、深紫墨线与硬阴影。
## 交互与动效品味
短促反馈，保留上下文。
## 响应式与可访问性
多端自适应与对比度。
## 验收清单
桌面与移动端验收。
'''


class CanonicalStyleTests(unittest.TestCase):
    def test_repository_style_is_valid_and_two_layered(self):
        text = (ROOT / 'DESIGN.md').read_text(encoding='utf-8')
        self.assertEqual(publish.validate_style(text), hashlib.sha256(text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(text), text)
        for expected in (
            'version: "3.0"',
            'cupertino-tonal',
            'scholarly-atlas',
            'spatial-studio',
            'comic-panel',
            'spatial-panel',
            'divider: "#dfd8ec"',
            'lining-nums tabular-nums',
            '## 个人审美底座',
            '## Comic 风格主题',
        ):
            self.assertIn(expected, text)
        self.assertLessEqual(len(text.encode('utf-8')), 9000)
        comic_tokens = (ROOT / 'tokens' / 'comic.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(inject.validate_style(comic_tokens, 'tokens/comic.dtcg.json'), comic_tokens)

    def test_scholarly_atlas_theme_and_dtcg_tokens_are_valid(self):
        atlas_path = ROOT / 'themes' / 'scholarly-atlas.md'
        atlas_text = atlas_path.read_text(encoding='utf-8')
        self.assertEqual(publish.validate_style(atlas_text, 'themes/scholarly-atlas.md'), hashlib.sha256(atlas_text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(atlas_text, 'themes/scholarly-atlas.md'), atlas_text)
        self.assertEqual(
            publish.validate_themes(ROOT),
            ['cupertino-tonal', 'scholarly-atlas', 'spatial-studio'])
        for expected in (
            'version: "3.0"',
            'slug: "scholarly-atlas"',
            'canvas: "#f4f1ea"',
            'copperInk: "#965c39"',
            'edgeConverge: "#296b68"',
            'stage: "17px"',
            'xs: "4px"',
            'Noto Serif SC',
            'lining-nums tabular-nums',
            '## Scholarly Atlas 风格主题',
        ):
            self.assertIn(expected, atlas_text)
        token_text = (ROOT / 'tokens' / 'scholarly-atlas.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(inject.validate_style(token_text, 'tokens/scholarly-atlas.dtcg.json'), token_text)
        token_data = json.loads(token_text)
        self.assertEqual(token_data['dimension']['radius']['stage']['$value'], '17px')
        self.assertNotIn('Georgia', token_data['typography']['fontFamily']['numeral']['$value'])

    def test_cupertino_tonal_theme_and_dtcg_tokens_are_valid(self):
        clean_path = ROOT / 'themes' / 'cupertino-tonal.md'
        clean_text = clean_path.read_text(encoding='utf-8')
        self.assertEqual(
            publish.validate_style(clean_text, 'themes/cupertino-tonal.md'),
            hashlib.sha256(clean_text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(clean_text, 'themes/cupertino-tonal.md'), clean_text)
        for expected in (
            'version: "3.0"',
            'slug: "cupertino-tonal"',
            'canvas: "#f4f6f9"',
            'baselineRow: "#f5f7fb"',
            'charcoal: "#18181b"',
            'accent: "#0071e3"',
            'cardRing: "rgba(15, 23, 42, 0.075)"',
            'panel: "12px"',
            'numeral:',
            'lining-nums tabular-nums',
            '[data-surface]',
            'preserveAspectRatio="none"',
            '## Cupertino Tonal 风格主题',
        ):
            self.assertIn(expected, clean_text)
        token_text = (ROOT / 'tokens' / 'cupertino-tonal.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(
            inject.validate_style(token_text, 'tokens/cupertino-tonal.dtcg.json'), token_text)
        token_data = json.loads(token_text)
        self.assertEqual(token_data['color']['surface']['charcoal']['$value'], '#18181b')
        self.assertEqual(token_data['dimension']['radius']['panel']['$value'], '12px')
        self.assertIn('numeral', token_data['typography']['fontFamily'])

    def test_spatial_studio_theme_and_dtcg_tokens_are_valid(self):
        studio_path = ROOT / 'themes' / 'spatial-studio.md'
        studio_text = studio_path.read_text(encoding='utf-8')
        self.assertEqual(
            publish.validate_style(studio_text, 'themes/spatial-studio.md'),
            hashlib.sha256(studio_text.encode()).hexdigest())
        self.assertEqual(inject.validate_style(studio_text, 'themes/spatial-studio.md'), studio_text)
        for expected in (
            'version: "3.0"',
            'slug: "spatial-studio"',
            'shell: "#F7FAFE"',
            'canvas: "#FFFFFF"',
            'haloHover: "#F2F3F5"',
            'icePill: "#F8F9FF"',
            'indigo: "#3C49DD"',
            'verifiedInk: "#008022"',
            'omnibox: "20px"',
            'halo: "18px"',
            'workspace: "16px"',
            'card: "12px"',
            'lining-nums tabular-nums',
            '## Spatial Studio 风格主题',
        ):
            self.assertIn(expected, studio_text)
        token_text = (ROOT / 'tokens' / 'spatial-studio.dtcg.json').read_text(encoding='utf-8')
        self.assertEqual(
            inject.validate_style(token_text, 'tokens/spatial-studio.dtcg.json'), token_text)
        token_data = json.loads(token_text)
        self.assertEqual(token_data['color']['surface']['shell']['$value'], '#F7FAFE')
        self.assertEqual(token_data['color']['brand']['indigo']['$value'], '#3C49DD')
        self.assertEqual(token_data['dimension']['radius']['halo']['$value'], '18px')

    def test_missing_required_section_fails(self):
        with self.assertRaisesRegex(publish.PublishError, 'sections'):
            publish.validate_style(VALID_STYLE.replace('## Comic 风格主题', ''))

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

    def test_theme_flag_routes_across_all_four_themes_and_guards_conflicts(self):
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
        with self.assertRaisesRegex(inject.TasteError, 'unknown theme'):
            inject.resolve_target_path(None, 'cyberpunk')
        with self.assertRaisesRegex(inject.TasteError, 'conflicting --path'):
            inject.resolve_target_path('DESIGN.md', 'studio')
        with tempfile.TemporaryDirectory() as directory:
            empty_cache = Path(directory) / 'cache'
            stdout = io.StringIO()
            with mock.patch.dict(os.environ, {'GH_CLI': '/nonexistent/gh'}), mock.patch('sys.stdout', stdout):
                code = inject.main(['--theme', 'studio', '--cache-dir', str(empty_cache), '--local-dir', str(ROOT)])
            self.assertEqual(code, 0)
            self.assertIn('path=themes/spatial-studio.md', stdout.getvalue())
            self.assertIn('Spatial Studio', stdout.getvalue())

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
                'bubble', 'comic-panel', 'evidence-card',
                'spatial-panel', 'tonal-panel', 'tree-card',
            ])
        bubble_css = (ROOT / 'components' / 'bubble' / 'bubble.css').read_text(encoding='utf-8')
        self.assertNotIn('filter: drop-shadow', bubble_css)

        comic_panel_css = (ROOT / 'components' / 'comic-panel' / 'comic-panel.css').read_text(encoding='utf-8')
        self.assertIn('translate(1px, 1px)', comic_panel_css)
        self.assertIn('.ft-comic-unit', comic_panel_css)

        tonal_css = (ROOT / 'components' / 'tonal-panel' / 'tonal-panel.css').read_text(encoding='utf-8')
        tonal_html = (ROOT / 'components' / 'tonal-panel' / 'tonal-panel.html').read_text(encoding='utf-8')
        self.assertIn('[data-surface="recessed"]', tonal_css)
        self.assertIn('.ft-tonal-baseline-row', tonal_css)
        self.assertIn('(hover: hover) and (pointer: fine)', tonal_css)
        self.assertNotIn('style="', tonal_html)

        tree_css = (ROOT / 'components' / 'tree-card' / 'tree-card.css').read_text(encoding='utf-8')
        evidence_css = (ROOT / 'components' / 'evidence-card' / 'evidence-card.css').read_text(encoding='utf-8')
        evidence_html = (ROOT / 'components' / 'evidence-card' / 'evidence-card.html').read_text(encoding='utf-8')
        self.assertNotIn('overflow: hidden', tree_css)
        self.assertNotIn('Georgia', tree_css)
        self.assertNotIn('Georgia', evidence_css)
        self.assertIn('.ft-edge-converge', tree_css)
        self.assertIn('.ft-source-tag', evidence_css)
        self.assertNotIn('style="', evidence_html)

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
        self.assertIn('lining-nums tabular-nums', spatial_css)
        self.assertIn('href="#matrix-specimen"', spatial_html)
        self.assertIn('href="#verify-specimen"', spatial_html)
        self.assertIn('class="ft-specimen-note"', spatial_html)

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
                'theme-atlas.svg', 'theme-clean.svg', 'theme-comic.svg', 'theme-studio.svg',
            ])
        self.assertEqual(publish.component_modules([
            'DESIGN.md', 'README.md', 'themes/README.md', 'themes/spatial-studio.md',
            'tokens/spatial-studio.dtcg.json', 'assets/hero-desk.jpg', 'assets/theme-comic.svg',
            'components/spatial-panel/spatial-panel.css',
            'skills/frontend-taste-inject/SKILL.md', 'tests/test_frontend_taste.py',
        ]), ['spatial-panel'])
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
        for name in ('frontend-taste-inject', 'frontend-taste-publish'):
            skill_dir = ROOT / 'skills' / name
            text = (skill_dir / 'SKILL.md').read_text(encoding='utf-8')
            self.assertTrue(text.startswith('---\nname: ' + name + '\n'))
            self.assertIn('description:', text.split('---', 2)[1])
            self.assertTrue(any((skill_dir / 'scripts').glob('*.py')))
        inject_skill = (ROOT / 'skills' / 'frontend-taste-inject' / 'SKILL.md').read_text(encoding='utf-8')
        self.assertLessEqual(len(inject_skill.encode('utf-8')), 3200)
        self.assertIn('spatial-studio', inject_skill)


if __name__ == '__main__':
    unittest.main()
