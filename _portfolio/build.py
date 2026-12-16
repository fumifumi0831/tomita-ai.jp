import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from pathlib import Path
from html import escape
items=json.loads(Path('works.json').read_text())
def app(row):
 d={k:escape(v) for k,v in row.items()}
 assert Path('..',d['img']).is_file()
 target=''
 if 'inquiry' in d:
  assert d['inquiry'].startswith('mailto:info@tomita-ai.jp?')
  target='<a class="launch" href="{inquiry}">利用について相談する</a>'.format(**d)
 elif 'link' in d:
  assert d['link']=='subsidy.html' or d['link'].startswith('https://')
  target='<a class="launch" href="{link}" target="_blank" rel="noopener" aria-label="{title}：{action}（新しいタブ）">{action}</a>'.format(**d)
 return ('<article class="product" data-type="アプリ"><img src="{img}" alt="" loading="lazy"><div class="productbody"><h3>{title}</h3><p>{body}</p><div class="productfoot"><span>{label}</span>'.format(**d)+target+'</div></div></article>')
def render(row):
 if row['type']=='アプリ':return app(row)
 d={k:escape(v) for k,v in row.items()}
 t=d['type']
 s=f'<article data-type="{t}">'
 if 'img' in d:
  assert Path('..',row['img']).is_file()
  s+='<img src="{img}" alt="" loading="lazy">'.format(**d)
 s+='<div class="tag">{type}　／　{label}</div><h3>{title}</h3><p>{body}</p>'.format(**d)
 if 'quote' in d:s+='<blockquote>{quote}<small>講座後に参加者からいただいたご報告</small></blockquote>'.format(**d)
 if 'link' in d:
  assert d['link'].startswith('https://')
  s+='<a href="{link}" target="_blank" rel="noopener">{action}</a>'.format(**d)
 if 'english' in d:s+='　<a href="{english}" target="_blank" rel="noopener">英語版を読む</a>'.format(**d)
 return s+'</article>'
s=Path('template.html').read_text()
books=[x for x in items if x['type']=='著書']
book_html='<div class="books"><h3>著書　{label}</h3><strong>『{title}』</strong><p>{body}</p><a class="line" href="{link}" target="_blank" rel="noopener">{action}</a></div>'
s=s.replace('@@BOOKS@@',''.join(book_html.format(**{k:escape(v) for k,v in b.items()}) for b in books))
topics=json.loads(Path('interests.json').read_text())
topic_html='<div class="topic"><h3>{title}</h3><p>{body}</p><a href="{url}">{link}</a></div>'
s=s.replace('@@TOPICS@@',''.join(topic_html.replace('<a ', '<a target="_blank" rel="noopener" ' if row['url'].startswith('https://') else '<a ').format(**{k:escape(v) for k,v in row.items()}) for row in topics))
featured=[x for x in items if x.get('launch')=='yes']
others=[x for x in items if x['type']!='アプリ' or x.get('launch')!='yes']
cards=[render(x) for x in featured+others]
start='<section class="band" id="works"><div class="wrap"><div class="label">'
news='<div class="updates">'+''.join(f'<a href="{x.get("link") or "works.html?type="+x["type"]}"><strong>{x["label"]}</strong><span>{x["title"]}</span></a>' for x in sorted((r for r in items if "予定" in r["label"]),key=lambda r:r["label"]))+'</div>'
products=''.join(render(x) for x in featured[:2])
selected=''.join(render(x) for x in others[:2])
home=start+'APPS</div><h2>公開中のアプリ</h2><div class="showcase pair">'+products+'</div><div class="label nextsection">SELECTED WORKS</div><h2>研究と地域での活動</h2><div class="showcase pair">'+selected+'</div>'+news+'<div class="more"><a href="works.html">すべての実績を見る</a></div></div></section>'
Path('../index.html').write_text(s.replace('@@WORKS@@',home))
filters=''.join(f'<button aria-pressed="{str(i==0).lower()}">{escape(t)}</button>' for i,t in enumerate(['すべて',*dict.fromkeys(x['type'] for x in items)]))
page=s.split('<main>')[0].replace('href="#','href="index.html#').replace('index.html#works','#works').replace('<title>','<title>実績一覧 | ')+'<main class="archive">'+start+'WORKS</div><h1 style="font-size:clamp(32px,4vw,48px)">実績一覧</h1><div class="filters" role="group" aria-label="分野で絞り込む">'+filters+'</div><div class="showcase pair">'+''.join(cards)+'''</div><div class="more"><a href="index.html">トップに戻る</a></div></div></section></main>
<script>
const filters=document.querySelectorAll('.filters button');
filters.forEach((btn,i)=>btn.onclick=()=>{
 filters.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
 document.querySelectorAll('article').forEach(a=>a.hidden=i!==0&&a.dataset.type!==btn.textContent)
})
const selected=new URLSearchParams(location.search).get('type');
Array.from(filters).find(b=>b.textContent===selected)?.click()
</script><footer'''+s.split('<footer')[1]
Path('../works.html').write_text(page)

head=s.split('<main>')[0].replace('href="#','href="index.html#').replace('<title>','<title>東京の補助金・助成金さがし | ')
sub=Path('subsidy-template.html').read_text()
Path('../subsidy.html').write_text(head+sub+'<footer'+s.split('<footer')[1])
