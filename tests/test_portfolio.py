import unittest, sys, json
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import build

class Doc(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.ids=[]; self.hrefs=[]; self.articles=0; self.details=0; self.lang=None; self.tags=[];self.feed(source)
    def handle_starttag(self,t,attrs):
        a=dict(attrs);self.tags.append(t)
        if 'id' in a: self.ids.append(a['id'])
        if 'href' in a: self.hrefs.append(a['href'])
        if t=='article': self.articles+=1
        if t=='details': self.details+=1
        if t=='html': self.lang=a['lang']

class TestPortfolio(unittest.TestCase):
    def test_generated_current(self):
        for lang,name in [('en','index.html'),('fr','fr.html')]:
            self.assertEqual((ROOT/name).read_text(),build.render(lang))
    def test_six_cases_and_navigation(self):
        for lang,name in [('en','index.html'),('fr','fr.html')]:
            d=Doc((ROOT/name).read_text())
            self.assertEqual(d.lang,lang)
            self.assertEqual(d.articles,6)
            self.assertEqual(d.details,6)
            self.assertEqual(len(set(d.ids)),len(d.ids))
            for p in build.DATA:
                self.assertIn('case-'+p['id'],d.ids)
                self.assertIn(build.GITHUB+p['repo'],d.hrefs)
                for l in p['links']: self.assertIn(l['url'],d.hrefs)
            for h in d.hrefs:
                if h.startswith('#'): self.assertIn(h[1:],d.ids)
                elif not h.startswith('https://'): self.assertTrue((ROOT/h.split("?",1)[0]).exists(),h)
    def test_no_network_scripts_or_forms(self):
        for n in ['index.html','fr.html']:
            d=Doc((ROOT/n).read_text())
            for tag in ['script','iframe','form','embed','object']: self.assertNotIn(tag,d.tags)
    def test_public_claim_boundaries(self):
        for lang in ['en','fr']:
            for p in build.DATA:
                self.assertTrue(p[lang]['limits'])
                if p['id']=='oblidia':
                    self.assertFalse(p[lang]['metrics'])
                    self.assertEqual(len(p[lang]['flow']),4)
                else:
                    self.assertEqual(len(p[lang]['metrics']),3)
if __name__=='__main__': unittest.main()
