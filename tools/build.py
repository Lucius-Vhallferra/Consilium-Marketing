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
    refs = sorted((SKILL/'references').glob('*.md'))
    main = re.sub(r'\[([^]]+)\]\(references/[^)]+\)', r'\1',main)
    sections = [main] + ['# references/'+f.name+'\n\n'+f.read_text(encoding='utf-8') for f in refs]
    sections.extend(f.read_text(encoding='utf-8') for f in LEGAL)
    (ROOT/'portable/Inicio-rapido.txt').write_text(main+'\n',encoding='utf-8')
    manual = ROOT / 'portable/Consilium-Marketing.txt'
    manual.write_text('\n\n'.join(sections)+'\n',encoding='utf-8')
    install = DIST / 'consilium-marketing.zip'
    src = [(f, f.relative_to(ROOT).as_posix()) for f in sorted(SKILL.rglob('*')) if f.is_file() and f.suffix in {'.md','.py'}]
    archive(install, src + [(f, SKILL.name+'/'+f.name) for f in LEGAL])
    docs = LEGAL + [ROOT/n for n in ['Carta-del-fundador.md','Filosofia.md','README.md','README.en.md','DISCLAIMER.md','CONTRIBUTING.md','SECURITY.md','CODE_OF_CONDUCT.md','CHANGELOG.md']]
    docs.extend(ROOT/'web'/n for n in ['portada.png','descargar.png','download.png'])
    for directory in ['docs','portable','examples','Manual','Plantillas','Pruebas']:
        docs.extend(sorted((ROOT/directory).glob('*.*')))
    archive(DIST/'Consilium-Marketing-2.1-Kit.zip',[(install,install.name)]+[(p,p.relative_to(ROOT).as_posix()) for p in docs]+src)

if __name__ == '__main__':
    build()
