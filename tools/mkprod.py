# DOC: Sinh product.html (bỏ dòng <!--riêng-->) (trang Sản phẩm; D37: chỉ Development, hiện build.sh vẫn chép lên Staging tới khi xong #60) từ docs/product.md (#70), cùng khung với design-system.html (hero, thanh trang, mục lục, card). Dùng: python3 tools/mkprod.py [nguồn, mặc định docs/product.md] [đích, mặc định product.html]. Chạy sau mỗi lần sửa docs/product.md; check.sh (prod) báo lỗi nếu quên.
import sys
import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));OUT=_o.path.join(ROOT,"tools",".out");T="file://"+_o.path.join(OUT,"_t.html")
import re,markdown
src=open(sys.argv[1] if len(sys.argv)>1 else _o.path.join(ROOT,'docs','product.md')).read()
# Bản công khai: bỏ dòng đánh dấu <!--riêng--> (thông tin kinh doanh, nội bộ: D27)
src='\n'.join(l for l in src.split('\n') if '<!--riêng-->' not in l)
title=re.search(r'^# (.+)$',src,re.M).group(1);src=re.sub(r'^# .+\n','',src,count=1)
body=markdown.markdown(src,extensions=['tables']).replace('<table>','<table class="t">')
parts=re.split(r'(?=<h2>)',body);intro,secs=parts[0],parts[1:]
toc='';cards=''
for k,p in enumerate(secs):
    h=re.match(r'<h2>(?:(\d+)\.\s*)?(.*?)</h2>',p);num=h.group(1) or str(k);name=h.group(2);rest=p[h.end():]
    sid=f'pd-{num}';toc+=f'<a href="#{sid}"><b>{num}</b>{re.sub("<[^>]+>","",name)}</a>'
    rest=rest.replace('<h3>','<p class="eyebrow" style="margin-top:20px">').replace('</h3>','</p>')
    cards+=f'<section class="card" id="{sid}">\n  <div class="card-head"><span class="num">{num}</span><h3>{name}</h3></div>\n  {rest}</section>\n'
html=f'''<!DOCTYPE html>
<html lang="vi"><head>
<meta name="robots" content="noindex, nofollow"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sản phẩm – Agile Prism</title><link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<script>/* Đầu head (#119, #139): ap-rl = tải lại có chỗ đọc đã lưu, giữ lớp phủ từ lần vẽ đầu tới khi cuộn xong. --plw: lớp phủ chờ đủ 150 ms tính từ lúc bắt đầu chuyển trang. __plt, __plf, __plv: lúc script này chạy, lúc khung vẽ đầu, lúc lớp phủ thật sự thấy được (hết chờ plWait) (để giữ lớp phủ ít nhất 400 ms). pl-carry, __pls, --plph: trang cũ đã hiện lớp phủ (plSeen) thì trang mới hiện tiếp, bản đồ nhỏ chạy tiếp từ hình trang cũ để lại (plRun: số ms đã chạy tới lúc trang cũ bị gỡ), đếm 400 ms từ lúc trang cũ hiện */(function(){{try{{var H=document.documentElement;window.__plt=performance.now();requestAnimationFrame(function(t){{window.__plf=t}});document.addEventListener('animationend',function(e){{if(e.animationName==='plWait')window.__plv=performance.now()}},true);H.style.setProperty('--plw',Math.max(0,150-performance.now())+'ms');var n=performance.getEntriesByType('navigation')[0];if((n&&n.type==='reload'||sessionStorage.getItem('newver')!==null)&&sessionStorage.getItem('apY')!==null)H.classList.add('ap-rl');var s=+sessionStorage.getItem('plSeen');sessionStorage.removeItem('plSeen');var r=+sessionStorage.getItem('plRun');sessionStorage.removeItem('plRun');if(s&&Date.now()-s<10000){{window.__plr=r;H.style.setProperty('--plph',(-r)+'ms');if(!H.classList.contains('ap-rl')){{H.classList.add('pl-carry');window.__pls=s}}}}}}catch(e){{}}}})()</script>
</head>
<body class="ds">
<div id="pgLoad" class="pg-load" role="status" aria-live="polite"><div class="pl-box"><span class="kb-ld" aria-hidden="true"><i></i><i></i><i></i></span><span class="pl-t">Đang mở Sản phẩm</span></div></div>
<header class="hero wrap">
  <a class="brand" href="index.html" aria-label="Agile Prism, về trang chính"><img src="logo.svg" alt="" width="40" height="40"><span><b>Agile Prism</b><small>Hiểu Agile bằng hình. Ôn PMI-ACP</small></span></a>
  <h1>Sản phẩm</h1>
  <div class="meta">{intro}</div>
  <nav class="pg-nav" aria-label="Các trang"><a href="index.html">Bản đồ trực quan</a><a href="product.html" aria-current="page">Sản phẩm</a><a href="design-system.html">Design system</a></nav>
  <nav class="ds-toc" aria-label="Mục lục trang Sản phẩm">{toc}</nav>
</header>
<main class="wrap">
{cards}</main>
<script src="core.js"></script><script>PGL.done()</script>
</body></html>'''
open(sys.argv[2] if len(sys.argv)>2 else _o.path.join(ROOT,'product.html'),'w').write(html);print(len(html))
