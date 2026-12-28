import re
import runpy
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from tools.build import ROOT, DIST, SKILL, build

class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build()
        cls.compare = staticmethod(runpy.run_path(str(SKILL/'scripts/tendencias.py'))['compare'])

    def test_csv(self):
        self.assertIn('cambio en puntos 20.00',self.compare(ROOT/'examples/interes.csv',4))

    def test_missing_interval(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/'gaps.csv'
            p.write_text('Week,Series\n2025-01-05,1\n2025-01-19,8\n',encoding='utf-8')
            with self.assertRaises(ValueError):
                self.compare(p,1)

    def test_controls(self):
        for p in [SKILL/'SKILL.md',*(ROOT/'portable').glob('*.txt')]:
            s=p.read_text(encoding='utf-8')
            self.assertIn('Aplica el método según la intención de la consulta.',s)
            self.assertIn('Luis Saúz (Lucius Vhallferra)',s)
            stages=s.split('**Protocolo.**')[1].split('**Evidencia.**')[0]
            self.assertEqual(re.findall(r'^(\d+)\. ',stages,re.M),list(map(str,range(1,13))))

    def test_catalog(self):
        s=(SKILL/'references/referentes.md').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r'^(?:### |\| )(\d+)\. ',s,re.M),list(map(str,range(1,37))))

    def test_links(self):
        for p in ROOT.rglob('*.md'):
            for dest in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
                if not dest.startswith(('https://','http://','#')):
                    self.assertTrue((p.parent/dest).exists(),(p,dest))

    def test_edition(self):
        refs = SKILL / 'references'
        self.assertEqual(len(list(refs.glob('M??.md'))), 50)
        self.assertEqual(len(list((ROOT/'Plantillas').glob('*.csv'))), 15)
        with ZipFile(DIST/'Consilium-Marketing-2.1-Kit.zip') as kit:
            for f in ['Manual/Consilium-Manual-2.1.pdf','Filosofia.md','Carta-del-fundador.md','Plantillas/Laboratorio.html']:
                self.assertEqual(kit.read(f), (ROOT/f).read_bytes())
        manual = (ROOT/'portable/Consilium-Marketing.txt').read_text(encoding='utf-8')
        for f in refs.glob('*.md'):
            self.assertIn(f.read_text(encoding='utf-8').strip(), manual)
        for case in 'ABCD':
            s = (refs/f'caso-{case}.md').read_text(encoding='utf-8')
            self.assertEqual(len(re.findall(r'^\| \d\d ',s,re.M)),12)

    def test_packages(self):
        for name,prefix in [('consilium-marketing.zip','consilium-marketing/'),('Consilium-Marketing-2.1-Kit.zip','')]:
            with ZipFile(DIST/name) as z:
                self.assertIsNone(z.testzip())
                for f in ['LICENSE','NOTICE.md','AUTHORS.md']:
                    self.assertEqual(z.read(prefix+f),(ROOT/f).read_bytes())
                self.assertIn('consilium-marketing/SKILL.md',z.namelist())

    def test_supervision(self):
        refs = SKILL/'references'
        self.assertEqual(sorted(f.stem for f in refs.glob('M??.md')), [f'M{i:02}' for i in range(1,51)])
        rubric = (refs/'supervision.md').read_text(encoding='utf-8')
        weights = re.findall(r'^\| [^|]+ \| (\d+) \|', rubric, re.M)
        self.assertEqual(sum(map(int,weights)),100)
        with ZipFile(DIST/'consilium-marketing.zip') as z:
            for name in ('M49','M50','supervision','caso-D'):
                self.assertEqual(z.read(f'consilium-marketing/references/{name}.md'),(refs/f'{name}.md').read_bytes())

    def test_manual_pages(self):
        pdf = (ROOT/'Manual/Consilium-Manual-2.1.pdf').read_bytes()
        self.assertEqual(len(re.findall(rb'/Type\s*/Page\b',pdf)),86)
