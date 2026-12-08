import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
LANDING = 'https://freebeat.ai/flux-3-1-ai-image-generator'
CATALOG = ROOT / 'data/prompts.json'
PROMPT_DIR = ROOT / 'data/prompts'
START = '<!-- prompts:start -->'
END = '<!-- prompts:end -->'

def publish_catalog():
    entries = json.loads(CATALOG.read_text())
    seen = set()
    sections = []
    for entry in entries:
        ident = entry['id']
        prompt = entry['prompt']
        poster = entry['poster']
        mode = entry['mode']
        if not re.fullmatch(r'[a-z0-9-]+', ident) or ident in seen:
            raise ValueError(f'Invalid or duplicate prompt ID: {ident}')
        if mode not in {'text-to-image', 'image-edit'} or not 0 < len(prompt) <= 200:
            raise ValueError(f'Invalid mode or prompt length: {ident}')
        if poster != f'previews/{ident}.webp' or not (ROOT / poster).is_file():
            raise ValueError(f'Missing preview: {ident}')
        reference = entry.get('reference')
        if mode == 'image-edit' and (not reference or not (ROOT / reference).is_file()):
            raise ValueError(f'Missing input reference: {ident}')
        seen.add(ident)
        (PROMPT_DIR / f'{ident}.txt').write_text(prompt + '\n')
        tool = ('https://freebeat.ai/ai-image-generator?model=flux-3-image'
                if mode == 'text-to-image' else 'https://freebeat.ai/ai-image-edit?model=flux-3-image')
        link = f'{LANDING}?prompt_id={ident}'
        lines = [
            f"### {entry['title']}",
            '',
            f"[![{entry['title']}]({poster})]({link})",
            '',
            f"**{'Image Edit' if mode == 'image-edit' else 'Text to Image'} · {entry['aspectRatio']}**",
            '',
            f'> {prompt}',
            '',
            f'[Try it on freebeat →]({link}) · [Open the current tool]({tool})',
        ]
        if reference:
            lines.extend(['', f'Upload the [original reference]({reference}) to reproduce this edit.'])
        sections.append('\n'.join(lines))
    readme_path = ROOT / 'README.md'
    readme = readme_path.read_text()
    before, remaining = readme.split(START, 1)
    _, after = remaining.split(END, 1)
    readme_path.write_text(f'{before}{START}\n\n' + '\n\n'.join(sections) + f'\n\n{END}{after}')
    print(f'Validated and indexed {len(seen)} prompts with previews.')

if __name__ == '__main__':
    publish_catalog()
