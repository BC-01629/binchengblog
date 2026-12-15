import os, re, json
from pathlib import Path
out=Path(os.environ['READTHEDOCS_OUTPUT'])/'html'
out.mkdir(parents=True,exist_ok=True)
page=Path('index.html').read_text(encoding='utf8')
marker='id="snapshot">{'
assert page.count(marker)==1
url=os.getenv('BLOG_SUPABASE_URL','').rstrip('/')
key=os.getenv('BLOG_PUBLISHABLE_KEY','')
if (url or key) and '"discussion":' not in page.split(marker,1)[1].split('</script>',1)[0]:
    if not re.fullmatch(r'https://[a-z0-9-]+\.supabase\.co',url) or not re.fullmatch(r'sb_publishable_[a-zA-Z0-9_-]+',key):
        raise ValueError('Expected a Supabase URL and public publishable key')
    page=page.replace(marker,marker+'"discussion":'+json.dumps(dict(url=url,key=key))+',',1)
(out/'index.html').write_text(page,encoding='utf8')

(out/'version.json').write_bytes(Path('version.json').read_bytes())
