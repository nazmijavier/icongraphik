"""Build URL-installable packages and shadcn items from public Outline paths only."""
import gzip
import io
import json
import re
import tarfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'dist/icongraphik'
SITE = 'https://icongraphik.com'
SCHEMA = 'https://ui.shadcn.com/schema/'


def components(name, body):
    paths = ElementTree.fromstring('<svg>' + body + '</svg>')
    assert all(p.tag == 'path' and set(p.attrib) <= {'fill', 'd', 'fill-rule'} for p in paths)
    attrs = [p.attrib for p in paths]
    jsx = body.replace('fill-rule=', 'fillRule=')
    tsx = f'''import type {{ SVGProps }} from "react"

export function {name}({{ width = 24, height = 24, ...props }}: SVGProps<SVGSVGElement>) {{
  return (
    <svg width={{width}} height={{height}} viewBox="0 0 24 24" fill="none" aria-hidden="true" {{...props}}>
      {jsx}
    </svg>
  )
}}
'''
    yield 'tsx', tsx
    for framework in ('react', 'native', 'vue'):
        props = {'width': 24, 'height': 24, 'viewBox': '0 0 24 24', 'fill': 'none'}
        if framework == 'vue':
            imports = 'import { h } from "vue"'
            root, path = '"svg"', '"path"'
        else:
            imports = 'import { createElement as h } from "react"'
            root, path = '"svg"', '"path"'
            if framework == 'native':
                imports += '\nimport Svg, { Path } from "react-native-svg"'
                root, path = 'Svg', 'Path'
        if framework != 'native':
            props['aria-hidden'] = True
        children = []
        for item in attrs:
            obj = json.dumps(item)
            if framework != 'vue':
                obj = obj.replace('"fill-rule"', '"fillRule"')
            children.append(f'h({path}, {obj})')
        inner = ',\n    '.join(children)
        if framework == 'vue':
            inner = '[' + inner + ']'
        yield framework, f'''{imports}
export default function {name}(props) {{
  return h({root}, {{ ...{json.dumps(props)}, ...props }},
    {inner}
  )
}}
'''
    yield 'svelte', f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true" {{...$$restProps}}>{body}</svg>\n'


def package(framework, files, version):
    ext = 'svelte' if framework == 'svelte' else 'js'
    manifest = {'name': '@icongraphik/' + framework, 'version': '0.1.0', 'type': 'module',
                'exports': {'./*': './*.' + ext}, 'license': 'MIT', 'sideEffects': False}
    peers = {'react': {'react': '>=17'}, 'native': {'react': '>=17', 'react-native-svg': '>=13'},
             'vue': {'vue': '>=3'}, 'svelte': {'svelte': '>=4'}}
    manifest['peerDependencies'] = peers[framework]
    files['package.json'] = json.dumps(manifest, indent=2)
    files['LICENSE'] = (ROOT / 'icongraphik/LICENSE').read_text()
    dest = PUBLIC / 'packages' / f'{framework}-{version}.tgz'
    dest.parent.mkdir(exist_ok=True)
    with gzip.GzipFile(str(dest), 'wb', mtime=0) as stream, tarfile.open(fileobj=stream, mode='w') as tar:
        for key, text in files.items():
            data = text.encode()
            info = tarfile.TarInfo('package/' + key)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))


def build(art, version):
    icons = {key: row['outline'] for key, row in sorted(art.items()) if row.get('outline', '').startswith('<')}
    assert icons and not any(key.startswith('ai/') for key in icons)
    counts = Counter(key.split('/')[1] for key in icons)
    folder = PUBLIC / 'r'
    folder.mkdir(exist_ok=True)
    items = []
    packages = {key: {} for key in ['react', 'native', 'vue', 'svelte']}
    for key, body in icons.items():
        category, slug = key.split('/')
        if counts[slug] > 1:
            slug = slug + '-in-' + category
        assert re.fullmatch('[a-z][a-z0-9-]*', slug) and slug+'.js' not in packages['react'], slug
        name = ''.join(word.capitalize() for word in slug.split('-')) + 'Icon'
        sources = dict(components(name, body))
        for framework, files in packages.items():
            ext = '.svelte' if framework == 'svelte' else '.js'
            files[slug + ext] = sources[framework]
        item = {'name': slug, 'type': 'registry:component', 'title': name,
                'description': f'IconGraphik Outline · {key}', 'categories': [category],
                'files': [{'path': f'icons/{slug}.tsx', 'type': 'registry:component', 'target': f'@components/icons/{slug}.tsx'}]}
        items.append(item)
        payload = dict(item, files=[dict(item['files'][0], content=sources['tsx'])])
        payload['$schema'] = SCHEMA + 'registry-item.json'
        (folder / (slug+'.json')).write_text(json.dumps(payload))
    catalog = {'$schema': SCHEMA+'registry.json', 'name': 'icongraphik', 'homepage': SITE, 'items': items}
    for path in [PUBLIC / 'registry.json', folder / 'registry.json']:
        path.write_text(json.dumps(catalog, separators=(',', ':')))
    keep = {row['name'] for row in items} | {'registry'}
    for path in folder.glob('*.json'):
        if path.stem not in keep:
            path.unlink()
    for key, files in packages.items():
        package(key, files, version)
    print('Developer packages and registry:', len(items), 'icons')


if __name__ == '__main__':
    import hashlib
    source = (ROOT / 'icongraphik/outline.json').read_bytes()
    version = hashlib.sha256(source + Path(__file__).read_bytes()).hexdigest()[:12]
    PUBLIC.mkdir(parents=True, exist_ok=True)
    build({key: {'outline': body} for key, body in json.loads(source).items()}, version)
