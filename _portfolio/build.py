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
from pathlib import Path
import re
from urllib.parse import quote
brand='富田AIデジタル活用支援事務所'
def page(path,title,body,subject='ご相談',extra=''):
 prompts={
 'education':('保護者向け講座のご相談','お子さんの学年や、家庭で気になっている場面を一つ教えてください。','保護者向けの講座について相談したいです。'),
 'team':('業務改善・講座のご相談','「毎月、ここに時間がかかる」など、普段の作業で気になることをお聞かせください。','団体や職場でのデジタル活用について相談したいです。'),
 'prototype':('新規事業・アプリ試作のご相談','「こんな人が、これに困っている」。そんなお話から、一緒に考えます。','新しい事業やアプリの試作について相談したいです。')}
 subject,hint,lead=prompts.get(path,(subject,'「こんなこと、できるのかな？」<br>まだうまく言葉にできない段階から、お気軽にどうぞ。',''))
 mail='mailto:info@tomita-ai.jp?subject='+quote(subject)+('&amp;body='+quote('富田さんへ\r\n\r\n'+lead+'\r\n\r\n') if lead else '')
 Path('../'+path+'.html').write_text(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{title}。富田郁哉による保護者向け生成AI講座、地域団体のデジタル活用支援、アプリ開発と研究のご紹介。"><title>{title}｜{brand}</title><link rel="icon" href="favicon.svg"><link rel="stylesheet" href="style.css?v=20261217">{extra}</head><body>
<header class="wrap" id="top"><a class="brand" href="index.html"><img src="favicon.svg" alt="">{brand}</a><button id="menu" aria-expanded="false" aria-controls="nav">メニュー</button><nav id="nav" aria-label="サイト内メニュー"><a href="index.html#story">大切にしていること</a><a href="index.html#news">最近の活動</a><a href="index.html#service">お手伝いできること</a><a href="index.html#works">つくったもの</a><a href="research.html">研究と本</a><a href="index.html#about">私のこと</a><a class="btn" href="#contact">相談する</a></nav></header>
{body}
<section id="contact" class="contact"><div class="wrap"><h2>ちょっと、お話ししませんか。</h2><p>{hint}</p><a class="btn" href="{mail}">メールで相談する</a><div class="email">info@tomita-ai.jp</div><small>兼業のため、お返事にお時間をいただくことがあります。</small></div></section>
<footer class="wrap"><span>© {brand}</span><a href="https://tomita-ai.jp/privacy.html">個人情報の取り扱い</a><a href="#top">上に戻る ↑</a></footer>
<script>const menuBtn=document.getElementById('menu'),links=document.getElementById('nav');function toggleMenu(on){{links.classList.toggle('open',on);menuBtn.setAttribute('aria-expanded',on);menuBtn.textContent=on?'閉じる':'メニュー'}}menuBtn.onclick=()=>toggleMenu(!links.classList.contains('open'));links.onclick=()=>toggleMenu(false);document.addEventListener('keydown',e=>{{if(e.key==='Escape'&&links.classList.contains('open')){{toggleMenu(false);menuBtn.focus()}}}});document.addEventListener('click',e=>{{if(!links.contains(e.target)&&e.target!==menuBtn)toggleMenu(false)}})</script></body></html>''')
def detail_heading(title):
 # Keep meaningful phrases together on small screens. Limit long titles to the 760px column.
 breaks = {
  '地域団体のための情報セキュリティ講座': '地域団体のための',
  '調べていること・書いたもの': '調べていること・',
 }
 prefix = breaks.get(title, title.partition('、')[0] + '、' if '、' in title else '')
 content = escape(title)
 if prefix and title.startswith(prefix):
  content = '<wbr>'.join(f'<span style="display:inline-block;max-width:100%">{escape(part)}</span>'
                         for part in (prefix, title[len(prefix):]))
 if len(title) < 16:
  return f'<h1>{content}</h1>'
 scale = min(1, 18 / len(title))
 return (f'<h1 style="font-size:clamp(24px,min(6.4vw,max(32px,{4.4*scale:g}vw)),{max(24,38*scale):g}px)">'
         f'{content}</h1>')

def detail(path,label,title,body,back='news',text='最近の活動'):
 heading=detail_heading(title)
 page(path,title,f'<main class="detail"><a href="index.html#{back}">← {text}に戻る</a><div class="eyebrow">{label}</div>{heading}{body}<div class="back"><a href="index.html#{back}">← {text}に戻る</a><a href="#top">上に戻る ↑</a></div></main>',title+'について')
services=[
('education','学校・保護者の方へ','子どもとAIの付き合い方','「AIがこう言ってたよ」。そんなとき、子どもにどんな言葉を返せるでしょうか。','小学校の保護者会やPTAの家庭教育講座を企画する方へ。主に高学年の家庭を想定していますが、これから使い始めるお子さんの保護者も参加できます。','保護者向け講座の一例（90分）','最初の30分は、家庭で迷った場面を持ち寄り、生成AIの仕組みと、もっともらしい間違いが起きることを学びます。','次の35分は「紙飛行機はなぜ飛ぶの？」を題材に、答えを聞く場合と、実験のヒントを聞く場合を比べます。個人情報を入力せず、講師の実演だけでも参加できます。','最後の25分は、親子の会話を練習します。「どこを折り直すと、もっと遠くまで飛ぶかな？」など、家庭で試す一言を持ち帰ります。','research.html','子どもと生成AIの研究・著書を読む'),
('team','企業・地域団体の方へ','日々の仕事とデジタル活用','名簿の引き継ぎから、AIを使ったお知らせづくりまで。身近な作業から考えます。','「この作業はあの人にしか分からない」。そう感じる仕事を一つ、教えてください。担当者が替わっても続けられる方法を一緒に探します。','たとえば、毎月のお知らせづくり','前回のお知らせを例に、原稿を集める人、書く人、確認する人の作業を順番に伺います。','架空の行事を題材にAIで下書きを作り、日時や会場、申し込み先を人が確認する手順を試します。','次の担当者が使えるひな形とチェック項目をまとめます。情報の取り扱いが気になる団体には、セキュリティ講座もご提案します。','security.html','すぎなみ協働プラザでの講座を読む'),
('prototype','新しい事業を考えている方へ','アイデアを動く形に','お客さまから何度も聞くお悩み。小さなアプリにして、一緒に試してみませんか。','企画書がなくても大丈夫です。使ってほしい人と、その人が最後に困った場面をお聞かせください。','最初の試作品ができるまで','たとえば「補助金が探しにくい」。制度名が分からないのか、条件を比べにくいのか。最近の具体的な出来事から掘り下げます。','最初に確かめたいことを一つ選びます。「制度名を知らなくても探せるか」なら、やりたいことから候補を選べる画面を作ります。','実際に触ってもらい、どこで手が止まるかを見ます。その結果から、次に直すところや本格的な開発に進むかを相談します。','subsidy.html','試作品の補助金・助成金さがしを使う')]
cards=''
flyer="""<section id="leaflet" aria-label="講座案内"><a href="ai-for-families.pdf" target="_blank" rel="noopener"><img src="leaflet.png" alt="講座案内のPDFを開く"></a><div><small>小学生の保護者向け　／　90分</small><h2>子どもの「なぜ？」を育てる<br>生成AIとの付き合い方</h2><p>講座の内容と講師紹介をA4一枚にまとめました。PTAの役員会や講座の企画会議でお使いください。</p><div class="flylinks"><a class="btn" href="ai-for-families.pdf" target="_blank" rel="noopener">講座案内を見る（PDF）</a><a href="ai-for-families.pdf" download="親子と生成AI_講座案内.pdf">保存する ↓</a></div></div></section>"""
security_flyer="""<section id="leaflet" aria-label="情報セキュリティ講座の資料"><a href="security-guide.pdf?v=2" target="_blank" rel="noopener"><img src="security-guide.jpg?v=2" alt="情報セキュリティ講座の案内を開く（PDF）"></a><div><small>地域団体向け　／　情報セキュリティ講座</small><h2>その名簿、今も見られるのは誰ですか？</h2><p>新しい担当者に名簿のリンクを送ったら、引き継ぎは完了でしょうか。架空の読書会を例に、共有設定や紙の控えについて一緒に考えます。</p><div class="flylinks"><a class="btn" href="security-guide.pdf?v=2" target="_blank" rel="noopener">講座案内を見る（PDF）</a><a href="security-worksheet.pdf" target="_blank" rel="noopener">ワークシート見本（PDF）</a></div></div></section>"""
prototype_flyer="""<section id="leaflet" aria-label="試作支援のサービス案内"><a href="prototype-guide.pdf" target="_blank" rel="noopener"><img src="prototype-guide.jpg" alt="アイデアを動く形に サービス案内のPDFを開く"></a><div><small>新しい事業を考えている方へ　／　試作支援</small><h2>ご相談から試作までの流れ</h2><p>「補助金・助成金さがし」を例に、最初に伺うことや、お渡しする試作品とメモについて、A4一枚にまとめました。</p><div class="flylinks"><a class="btn" href="prototype-guide.pdf" target="_blank" rel="noopener">案内を見る（PDF）</a><a href="prototype-guide.pdf" download="アイデアを動く形に_サービス案内.pdf">保存する ↓</a></div></div></section>"""
for slug,label,title,short,intro,heading,a,b,c,dest,link in services:
 cards+=f'<a href="{slug}.html"><span class="tag">{label}</span><h3>{title}</h3><p>{short}</p><strong>詳しく見る　→</strong></a>'
 insert={'education': flyer, 'prototype': prototype_flyer}.get(slug, '')
 detail(slug,'Services',title,f'<p>{label}。{short}</p><p>{intro}</p>{insert}<h2>{heading}</h2><ol class="steps"><li>{a}</li><li>{b}</li><li>{c}</li></ol>{security_flyer if slug=="team" else ""}<a class="row" href="{dest}">{link}</a><aside>内容と費用は、着手前にご相談します。日程が未定でも大丈夫です。<br><a href="#contact">この内容について相談する ↓</a></aside>','service','お手伝いできること')
news=[('2026.12.12','地域団体のための情報セキュリティ講座を開きました','security'),('2026.10','すぎなみ協働プラザで「ゆるっとIT相談」を担当しました','yuru'),('2025.06','日本メディカルAI学会で、紙カルテ電子化の研究を発表しました','medical')]
rows=''.join(f'<a class="row" href="{s}.html"><time>{d}</time><span>{t}</span></a>' for d,t,s in news)
page('index','「なんでだろう？」と「やってみよう。」',f'''<main>
<section class="hero wrap"><div class="copy"><h1>「<span class="mark">なんでだろう？</span>」と<br>「やってみよう。」</h1>
<p>気になったら、調べて、試してみる。<br>子どもの疑問も、仕事の困りごとも、<br>まずは一緒に考えるところから。<br>AIの講座やアプリづくりを通して、<br>皆さんの「やってみたい」を形にします。</p>
<div class="cta"><a class="btn" href="#service">お手伝いできること</a><a href="#story">大切にしていること ↓</a></div></div>
<img src="sky.webp" width="1536" height="1024" style="height:auto" alt="草原で紙飛行機の行方を見上げる親子"></section>
<div id="activity"></div><section class="tint news" id="news"><div class="wrap split"><div><div class="eyebrow">News</div><h2>最近の活動</h2><a href="works.html">実績一覧を見る →</a></div><div>{rows}</div></div></section>
<div id="interests"></div><section class="wrap band split" id="story"><div><div class="eyebrow">My thoughts</div><h2>私が大切にしていること</h2></div><div class="story"><p class="quote">いつまでも、<wbr><span style="display:inline-block;max-width:100%"><span style="white-space:nowrap">「なぜ？」を</span>楽しみたい。</span></p><p>子どもって、何度も「なんで？」と聞きますよね。ひとつ分かると、次の「なんで？」が出てくる。きっと、知ることそのものが楽しいんだと思います。</p><p>私自身、AIと一緒にものをつくっていて、ふと手が止まることがあります。「あれ、そもそも何のためにつくりたかったんだっけ？」。次々に出てくる提案を選ぶうちに、いつの間にか、行き先までAIに任せていました。</p><p>主導権は、いつも人に。だから最初に、どんなことをやってみたいのか、ゆっくりお聞きしたいんです。</p><a href="#about">私のこと　↓</a></div></section>
<div id="lectures"></div><section class="tint band" id="service"><div class="wrap"><div class="eyebrow">Services</div><h2>お手伝いできること</h2><div class="cards">{cards}</div></div></section>
<section class="wrap band pair"><img loading="lazy" src="images/lecture-20261212-speaker.jpg" alt="情報セキュリティ講座でお話しする富田郁哉"><div><div class="eyebrow">Together</div><h2>一緒に取り組んだこと</h2><h3>担当者が替わっても、名簿を守れるように。</h3><p>すぎなみ協働プラザで、地域団体の皆さんと情報管理の手順を振り返りました。参加者からは、団体での情報共有や引き継ぎの手順を見直したいという声がありました。</p><a href="security.html">講座で取り組んだことを読む　→</a></div></section>
<section id="works" class="tint band"><div class="wrap"><div class="eyebrow">Projects</div><h2>つくったもの</h2><div class="pair apps">
<div><a href="https://pochipochi.isshojikan.app/"><img loading="lazy" src="pochi.png" alt="ぽちぽちキーボードを開く"></a><h3>ぽちぽちキーボード</h3><p>キーを押したり画面に触れたりすると、絵と音が飛び出します。親子で遊べる、小さな子ども向けのアプリです。</p><a href="https://pochipochi.isshojikan.app/">無料で遊ぶ　↗</a></div>
<div><a href="subsidy.html"><img loading="lazy" src="subsidy.svg" alt="東京の補助金・助成金さがしを開く"></a><h3>東京の補助金・助成金さがし</h3><p>制度の名前を知らなくても、やりたいことと従業員数から候補を探せます。東京都内の事業者向けの試作版です。</p><a href="subsidy.html">無料で探す　→</a></div></div>
<p class="note">AIと話しながら探せる「補助金ナビゲーター」は有料サービスとして準備中です。<a href="mailto:info@tomita-ai.jp?subject=補助金ナビゲーターについて">利用について相談する</a></p></div></section>
<section class="band wrap split" id="research"><div><div class="eyebrow">Research &amp; Books</div><h2>調べていること・<br>書いたもの</h2></div><div><a href="research.html" class="row"><time>2027.02 予定</time><span>子どもに届く生成AIの安全策</span></a><a href="research.html#book" class="row"><time>2025　著書</time><span>『生成AIに奪われない子供を育てる』</span></a><a class="row" href="research.html#papers"><time>2019–2020</time><span>河川の研究論文と国際学会発表</span></a></div></section>
<div id="profile"></div><section class="band tint" id="about"><div class="wrap split"><img loading="lazy" class="portrait" src="profile.jpg" alt="富田郁哉"><div><div class="eyebrow">About me</div><h2>私のこと</h2><h3>富田 郁哉</h3><p>「富田さんと話していると、ついつい喋りすぎちゃう」とよく言われます。お話を聞いているうちに、私のほうが「それはどうしてですか？」と気になってしまうんです。</p><p>建設コンサルタント、ITコンサルタントを経て、現在は製薬企業でAIの導入とルールづくりに携わっています。個人では、杉並での相談会や講座、アプリ開発、研究に取り組んでいます。</p><p>一番ワクワクするのは、一緒に話していたアイデアが初めて画面で動く瞬間です。</p><a href="https://www.abeam.com/eu/ja/insights/003/">第2回 AI Challenge DAY グランプリ受賞記事（チーム）↗</a></div></div></section></main>''')
detail('security','2026.12.12　／　すぎなみ協働プラザ','地域団体のための情報セキュリティ講座','''<img src="images/lecture-20261212-speaker.jpg" alt="講座でお話しする富田郁哉"><h2><span style="display:inline-block;max-width:100%">名簿はどこにあって、</span><wbr><span style="display:inline-block;max-width:100%">誰が使える？</span></h2><p>地域団体では、日々の活動と並行して、限られた人数で情報管理も担っています。すぎなみ協働プラザにお話を伺い、そんな団体の皆さんに向けた講座を担当しました。</p><h2><span style="display:inline-block;max-width:100%">いつもの手順を、</span><wbr><span style="display:inline-block;max-width:100%">点検シートで振り返る</span></h2><p>会員名簿の扱いや、担当者が交代するときの引き継ぎを題材にしました。「名簿はどこにあるか」「担当を離れた方のアクセス権を誰が見直すか」。こうした問いを、団体に戻ってからも話し合えるようにするためです。</p><img loading="lazy" src="images/lecture-20261212-slide.jpg" alt="当日の講座の様子"><h2>参加者の声から</h2><p>情報を誰とどう共有するか。担当が替わるときに何を引き継ぐか。点検を通じて曖昧だったところに気づき、団体で話し合いたい、手順を見直したいという声がありました。</p><p>講座後のアンケートには、参加者20名のうち15名が回答しました。講座の内容については「とても良かった」が7名、「良かった」が8名。難しさは「ちょうどよかった」が14名、「やさしかった」が1名でした。</p><p><small>2026年12月12日実施の事後アンケートより。自由記述は複数の回答をもとに要約しています。</small></p><h2>講座を企画する方へ</h2><p>名簿の引き継ぎをテーマに、講座案内と架空の事例を使ったワークシート見本を新たに作りました。どちらもA4一枚です。</p><div class="flylinks"><a class="btn" href="security-guide.pdf?v=2" target="_blank" rel="noopener">講座案内を見る（PDF）</a><a href="security-worksheet.pdf" target="_blank" rel="noopener">ワークシート見本（PDF）</a></div><a class="row" href="team.html#leaflet">企業・地域団体向けの支援について</a>''')
detail('yuru','2026.10　／　すぎなみ協働プラザ','「ゆるプラ」で、ゆるっとIT相談','''<p>すぎなみ協働プラザの「ゆるプラ」で、地域団体の皆さんからITにまつわるご相談をお受けしました。</p><h2>相談の前に、整理しきらなくても大丈夫です。</h2><p>ITのことを相談しようとすると、何をどう説明したらいいか迷うこともあります。そんなときは、いつもどんなふうに作業しているか、お話しください。一緒に手順をたどりながら、どこが気になるのかを整理します。</p><a class="row" href="team.html">地域団体のお手伝いについて</a>''')
detail('medical','2025.06　／　日本メディカルAI学会','紙カルテの電子化を、AIで手伝えるか','''<p>紙のカルテから診断名や処方を一つずつ転記する作業。その手間を減らしながら、読み間違いにも気づけるようにするには、どんな画面がよいでしょうか。</p><h2>元の画像と、読み取った内容を見比べる</h2><p>AIが読み取った内容を原画像と並べ、人が確認して直せるアプリを試作しました。2025年6月、日本メディカルAI学会で研究内容を口演しました。</p><a href="https://jglobal.jst.go.jp/detail?JGLOBAL_ID=202602235876386856">発表の抄録を見る　↗</a><a class="row" href="prototype.html">アプリの試作について</a>''')
detail('research','Research &amp; Books','調べていること・書いたもの','''<h2>子どもに届く生成AIの安全策</h2><p>「保護者が確認してください」と書いてあったとき、何をどう確認すればよいのでしょうか。利用できる年齢を決めることと、AIの答えがその子に合っているかを見守ること。その違いに関心を持ち、研究しています。</p><p>2027年2月、情報処理学会「コンピュータと教育研究発表会」で発表予定です。</p><a href="education.html">保護者向けの講座案を読む →</a><h2 id="book">『生成AIに奪われない子供を育てる』</h2><p>2025年に「ふみペン」名義で執筆しました。AIと付き合うときにも、自分で考え、決める主導権を人が持つこと。私自身も親として考え続けているテーマです。</p><a href="https://amzn.asia/d/0bhrLdw5">Amazonで見る ↗</a><h2>医療とAI</h2><a href="medical.html">日本メディカルAI学会での発表を読む →</a><h2 id="papers">河川の研究論文と国際学会発表</h2><p>旧姓の八木郁哉で発表した研究です。</p>'''+''.join(render(x) for x in items if x['type']=='論文' or 'IAHR' in x['body']),'research','研究と本')

sub=Path('subsidy-template.html').read_text()
body=sub[sub.index('<main>'):].replace('class="label"','class="eyebrow"').replace('class="btn" href="index.html#works"','class="btn" href="index.html"')
page('subsidy','東京の補助金・助成金さがし',body,'補助金検索について',sub[:sub.index('<main>')])
filters=''.join(f'<button aria-pressed="{str(i==0).lower()}">{escape(t)}</button>' for i,t in enumerate(['すべて',*dict.fromkeys(x['type'] for x in items)]))
archive='<main class="wrap band archive" id="works"><div class="eyebrow">Works</div><h1>実績一覧</h1><div class="filters" role="group" aria-label="分野で絞り込む">'+filters+'</div><div class="allworks">'+''.join(render(x) for x in items)+'</div><a href="index.html">トップに戻る</a></main>'
archive+='''<script>
const filters=document.querySelectorAll('.filters button');
filters.forEach((btn,i)=>btn.onclick=()=>{
 filters.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
 document.querySelectorAll('article').forEach(a=>a.hidden=i!==0&&a.dataset.type!==btn.textContent)
})
const selected=new URLSearchParams(location.search).get('type');
Array.from(filters).find(b=>b.textContent===selected)?.click()
</script>'''
page('works','実績一覧',archive)
