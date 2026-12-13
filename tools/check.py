"""Check the static site offline with Python 3.10+."""
import json
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlsplit
from build import OUT, BASE
class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.links=[]
        self.tags=[]
    def handle_starttag(self,tag,attrs):
        self.tags.append(tag)
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        for key in ['href','src']:
            if key in a:self.links.append(a[key])
        if tag=='script':assert a['type']=='application/ld+json'
        if tag=='img':assert 'alt' in a

docs={}
for file in OUT.rglob('index.html'):
    data=file.read_text('utf8')
    check=Check()
    check.feed(data)
    assert check.tags.count('h1')==1
    canonical=BASE+file.relative_to(OUT).as_posix()[:-10]
    assert f'rel="canonical" href="{canonical}"' in data
    assert json.loads(data.split('application/ld+json">')[1].split('</script>')[0])['url']==canonical
    docs[file]=check
for file,page in docs.items():
    for link in page.links:
        url=urlsplit(link)
        if url.scheme:
            assert url.scheme=='https'
            if not link.startswith(BASE):continue
            target=OUT/link[len(BASE):]
        else:target=(file.parent/url.path).resolve()
        if target.is_dir():target=target/'index.html'
        assert target.is_relative_to(OUT) and target.is_file(),(file,link)
        if url.fragment:assert url.fragment in docs[target].ids
urls=[x.text for x in ET.parse(OUT/'sitemap.xml').iterfind('.//{*}loc')]
assert len(urls)==len(docs)==len(set(urls))
print('PASS',len(docs),'pages, links, fragments, JSON-LD and sitemap')
