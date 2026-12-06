from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
root = Path(__file__).resolve().parents[1]
out = root / 'docs' / 'downloads'
out.mkdir(exist_ok=True)
files = [root/'SKILL.md', root/'LICENSE'] + sorted((root/'references').glob('*.md')) + sorted((root/'sources').rglob('*'))
for filename, prefix in [('desci-navigator.zip', ''), ('desci-navigator-claude.zip', 'desci-navigator/')]:
    with ZipFile(out/filename, 'w', ZIP_DEFLATED) as archive:
        for file in files:
            if file.is_file() and file.name != '.gitkeep':
                archive.write(file, prefix + str(file.relative_to(root)))
    print(out/filename)
