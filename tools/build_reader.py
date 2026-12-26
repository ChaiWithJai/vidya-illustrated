"""Build the offline edition from the chapter Markdown using markdown-it-py."""
from markdown_it import MarkdownIt
from pathlib import Path
from base64 import b64encode
import re,html,json,os
os.chdir(Path(__file__).resolve().parents[1])
md=MarkdownIt('commonmark',{'html':True}).enable('table')
def embed(m):
 p=Path(m[1])
 return 'src="data:image/svg+xml;base64,'+b64encode(p.read_bytes()).decode()+'"'
def render(s):
 return re.sub(r'src="\.\./(figures/[^"]+)"',embed,md.render(s)).replace('../SOURCES.md','#sources')
out="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The Illustrated Analytics Engineer · Vidya</title>
<style>
*{box-sizing:border-box}body{background:#faf8f2;color:#203834;margin:0;font:20px/1.58 Georgia,serif}header,main{width:min(91%,720px);margin:auto}header{display:flex;align-items:center;gap:16px;padding:26px 0;border-bottom:1px solid #ced7d2}header,summary,footer,small,select,nav{font:600 15px/1.45 system-ui}header a{letter-spacing:2px;text-decoration:none}select{min-width:0;flex:1;padding:9px;background:white;border:1px solid #b9c9c3;border-radius:6px;color:inherit}a,summary{color:#00695e;text-underline-offset:4px}article{margin:42px 0 90px}h1{font-size:clamp(34px,6vw,54px);letter-spacing:-.04em;line-height:1.07}h2,h3{line-height:1.2;margin:1.6em 0 .6em}h2{font-size:1.42em}img{display:block;width:100%;height:auto;background:#fcfaf3;margin:1.5em auto;border:1px solid #e1ddce;border-radius:12px}pre{background:#163832;color:#e6ffef;padding:1.2em;border-radius:9px;overflow:auto;font-size:15px}code{font-size:.91em}details{background:#fff;border:1px solid #d1ded7;padding:18px;margin:28px 0;border-radius:8px}summary{cursor:pointer}summary:focus-visible{outline:2px solid #bd6326}footer{display:flex;justify-content:space-between;gap:14px;border-top:1px solid #ddd;padding-top:24px}blockquote{border-left:3px solid #ca7830;margin-left:0;padding-left:1em}nav a{display:block;padding:10px 0;border-bottom:1px solid #d1ded7;text-decoration:none}nav span{color:#5b6760;font-weight:400;display:block}table{font:14px system-ui;display:block;overflow:auto}td,th{padding:6px;border-bottom:1px solid #ccc}iframe{width:100%;border:0;height:950px}article{overflow-wrap:anywhere}small{color:#9d4521}article[hidden]{display:none}@media(max-width:550px){body{font-size:18px}header{gap:10px}pre{font-size:14px}article{margin-top:24px}img{width:100%}}@media print{header,footer{display:none}article{break-before:page}img,pre{break-inside:avoid}}
</style><header><a href="#contents">VIDYA</a><select aria-label="Chapter" onchange="location.hash=this.value"><option value="contents">Table of contents</option>"""
answers=Path('ANSWERS.md').read_text().split('<a id="answer-')
trials=json.loads(Path('tools/reader/picture_tests.json').read_text())
assert len(trials)==18
body='';toc='<article id="contents"><small>ILLUSTRATED CASES &nbsp; / &nbsp; 01–18</small><h1>The Illustrated Analytics Engineer</h1><p>A customer buys $10 of food and earns points for $20. The cashier reaches for the refund button. What would you check first?</p><p><a href="#receipt">Open the café case →</a></p><p><a href="#c1">Start at chapter 1</a> · <a href="#practice-1">Picture test</a></p><nav>'
for i,p in enumerate(re.findall(r'^\d+\. .*?\((chapters/[^)]+)\)',Path('CONTENTS.md').read_text(),re.M),1):
 s=Path(p).read_text().split('\n---\n')[0].split('\n# ')[1]
 title,s=s.split('\n',1)
 title=title.split('　')[1]
 trial=trials[i-1]
 trial['title']=title
 assert 1 <= trial['before'] < trial['after'] <= s.count('!['), title
 hook=re.search(r'^## (.*)',s,re.M)[1]
 ans=answers[i].split('\n\n',2)[2].split('[Return to chapter')[0]
 out+=f'<option value="c{i}">{i:02}　{title}</option>'
 if i in (1,6,11,15):
  group = re.findall(r'^## (.*)',Path('CONTENTS.md').read_text(),re.M)[(1,6,11,15).index(i)]
  toc+=f'<h2>{group}</h2>'
 toc+=f'<a href="#c{i}">{i:02}　{title}<span>{hook}</span></a>'
 s=s.replace('In the [offline reader](../README.md#take-the-picture-test-offline), choose **Café receipt**','[Try the interactive receipt](#receipt)')
 s=s.replace('In the [offline reader](../README.md#take-the-picture-test-offline), choose **Frame experiment**.', '[Try the frame experiment](#experiment).')
 body+=f'<article hidden id="c{i}"><small>CHAPTER {i:02}　/　18</small><h1>{title}</h1><a href="#practice-{i}">Try the picture first →</a>'+render(s)+'<details><summary>Check your answer</summary>'+render(ans)+'</details><footer><a href="#contents">Contents</a>'
 if i>1:body+=f'<a href="#c{i-1}">← Previous</a>'
 body+=(f'<a href="#c{i+1}">Next chapter →</a>' if i<18 else '<a href="#sources">Sources →</a>')+'</footer></article>'
body+='<article hidden id="receipt"><a href="#c5">← Chapter 5</a><iframe title="The café receipt" srcdoc="'+html.escape(re.sub('<nav>.*?</nav>','',Path('tools/reader/receipt.html').read_text(),flags=re.S),quote=True)+'"></iframe></article>'
out+='<option value="practice">Picture test</option><option value="receipt">Café receipt</option><option value="experiment">Frame experiment</option><option value="sources">Sources</option></select></header><main>'+toc+'<a href="#sources">Course sources</a></nav></article>'+body
out+='<article hidden id="experiment"><a href="#c3">← Chapter 3</a><iframe title="Frame experiment" srcdoc="'+html.escape(Path('tools/reader/experiment.html').read_text(),quote=True)+'"></iframe></article>'
out+='<article hidden id="sources">'+md.render(Path('SOURCES.md').read_text().replace('(README.md)','(#contents)'))+'</article>'
out+=Path('tools/reader/picture_test.html').read_text().replace('TRIALS',json.dumps([{k:v for k,v in t.items() if k!='issue'} for t in trials],ensure_ascii=False))
out+='''</main><script>function route(){let match=location.hash.match(/^#practice(?:-([0-9]+))?$/);if(match)openTrial(match[1]);let dest=match?el('practice'):document.getElementById(location.hash.slice(1))||document.getElementById('contents');for(let a of document.querySelectorAll('main>article'))a.hidden=a!==dest;document.querySelector('select').value=dest.id;document.title=(dest.querySelector('h1')?.textContent||(dest.id==='receipt'?'Café receipt':'Frame experiment'))+' · Vidya';window.scrollTo(0,0)}addEventListener('hashchange',route);route()</script></html>'''
Path('reader.html').write_text(out)
