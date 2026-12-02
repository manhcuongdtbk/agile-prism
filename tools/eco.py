# DOC: Nhãn ECO (#173): mọi mục số (.card id s*) có nhãn ngay dưới tiêu đề; chỉ các mục trong XAM được nhãn xám "không thuộc Task riêng"; đủ 24 task ACP, mỗi chip trỏ tới 1 dòng của bảng Độ phủ. Phải ra [] ở dòng cuối.
import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));OUT=_o.path.join(ROOT,"tools",".out");T="file://"+_o.path.join(OUT,"_t.html")
from playwright.sync_api import sync_playwright
XAM=['s1-5','s1-6','s6-5','s6-6','s6-8']  # PO chốt 02/12: chip xám, không ép gắn Task
JS=r'''(xam)=>{const bad=[];const rows=new Set([...document.querySelectorAll('table.ecov tr[id^="eco-"]')].map(r=>r.id));
 if(rows.size!==24)bad.push('bảng Độ phủ có '+rows.size+'/24 task');const used=new Set();
 document.querySelectorAll('.card[id^="s"]').forEach(c=>{const w=c.querySelector(':scope>.card-head+.eco-tag');if(!w){bad.push(c.id+' thiếu nhãn');return}
  const a=[...w.querySelectorAll('a')],x=w.querySelector('.x');
  if(xam.includes(c.id)){if(a.length||!x)bad.push(c.id+' phải là chip xám')}else{if(!a.length)bad.push(c.id+' không có Task')}
  a.forEach(e=>{const id=e.getAttribute('href').slice(1);if(!rows.has(id))bad.push(c.id+' trỏ sai '+id);used.add(id)});
  if(w.scrollWidth>w.clientWidth+1)bad.push(c.id+' nhãn tràn ngang')});
 rows.forEach(r=>{if(!used.has(r))bad.push(r+' không mục nào gắn')});
 const d=document.querySelector('.eco-door a[href="#on-eco"]');if(!d||!document.getElementById('on-eco'))bad.push('thiếu cửa Ôn theo ECO');return bad}'''
with sync_playwright() as p:
    b=p.chromium.launch();allb=[]
    for w,h in ((1440,900),(384,719)):
        pg=b.new_page(viewport={'width':w,'height':h});pg.goto(T);pg.wait_for_timeout(900);r=pg.evaluate(JS,XAM);print(w,r);allb+=[f'{w}: {x}' for x in r]
    print(allb)
