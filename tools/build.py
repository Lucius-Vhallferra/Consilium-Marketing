"""Genera los archivos de distribución de Consilium Marketing."""
import re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'consilium-marketing'
DIST = ROOT / 'dist'
LEGAL = [ROOT / 'LICENSE', ROOT / 'NOTICE.md', ROOT / 'AUTHORS.md']

def archive(target, entries):
    with ZipFile(target, 'w') as out:
        for path, name in entries:
            info = ZipInfo(name)
            info.external_attr = 0o100644 << 16
            out.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)

def build():
    DIST.mkdir(exist_ok=True)
    main = (SKILL / 'SKILL.md').read_text(encoding='utf-8').split('---',2)[2].strip()
    refs = re.findall(r'\((references/[^)]+)\)',main)
    main = re.sub(r'\[([^]]+)\]\(references/[^)]+\)', r'\1 (ver anexo)',main)
    sections = [main] + [(SKILL / ref).read_text(encoding='utf-8') for ref in refs]
    sections.append('Aplica el control de ejecución obligatorio antes de entregar. El lector de CSV está incluido en la skill instalable. Consulta LICENSE y NOTICE.md para el uso y la redistribución.')
    manual = ROOT / 'portable/Consilium-Marketing.txt'
    manual.write_text('\n\n'.join(sections)+'\n',encoding='utf-8')
    install = DIST / 'consilium-marketing.zip'
    src = [(f, f.relative_to(ROOT).as_posix()) for f in sorted(SKILL.rglob('*')) if f.is_file() and f.suffix in {'.md','.py'}]
    archive(install, src + [(f, SKILL.name+'/'+f.name) for f in LEGAL])
    docs = LEGAL + [ROOT/n for n in ['README.md','README.en.md','DISCLAIMER.md','CONTRIBUTING.md','SECURITY.md','CODE_OF_CONDUCT.md','CHANGELOG.md']]
    for directory in ['docs','portable','examples']:
        docs.extend(sorted((ROOT/directory).glob('*.*')))
    archive(DIST/'Consilium-Marketing-1.0-Kit.zip',[(install,install.name)]+[(p,p.relative_to(ROOT).as_posix()) for p in docs]+src)

if __name__ == '__main__':
    build()
