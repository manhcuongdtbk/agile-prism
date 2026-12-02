# DOC: Nút Góp ý (#9): mở drawer, tự kèm thông số, gửi đạt thì đóng và báo số issue, gửi lỗi thì giữ chữ, Esc đóng; MacBook 1440 và S23U dọc không tràn ngang, ô nhập chữ ≥ 16px (điện thoại không tự phóng to). /api/feedback được giả bằng init script. Phải ra [] ở dòng cuối.
import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));OUT=_o.path.join(ROOT,"tools",".out");T="file://"+_o.path.join(OUT,"_t.html")
from playwright.sync_api import sync_playwright
INIT=r'''(()=>{const f=window.fetch;window.__fb=[];window.__fbMode=200;window.fetch=(u,o)=>{if(String(u).includes('/api/feedback')){window.__fb.push(JSON.parse(o.body));
 return Promise.resolve(new Response(JSON.stringify(window.__fbMode===200?{number:201}:{error:'máy chủ chưa cấu hình'}),{status:window.__fbMode}))}return f(u,o)}})()'''
bad=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in ((1440,900),(384,719)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=w<500,is_mobile=w<500,device_scale_factor=2.8125 if w<500 else 2)
        c.add_init_script(INIT);pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(T+'#s2-5');pg.wait_for_timeout(2200)  # trang mở thẳng tới mục cần khoảng 2 giây để ổn định chỗ cuộn ở S23U
        k=lambda m:bad.append(f'{w}: {m}')
        if not pg.is_visible('#fbBtn'):k('không thấy nút Góp ý');continue
        if pg.evaluate("document.querySelector('nav.top .wrap').scrollWidth>document.querySelector('nav.top .wrap').clientWidth+1") and w>500:k('thanh trên tràn')
        pg.click('#fbBtn');pg.wait_for_timeout(200)
        if not pg.is_visible('#fbD'):k('drawer không mở')
        m=pg.text_content('#fbM')
        if 'Chỉ chủ sản phẩm' not in pg.text_content('#fbD'):k('thiếu câu báo ai đọc góp ý')
        for s in ('mục 2.5','commit','mật độ','cảm ứng'):
            if s not in m:k('thiếu "'+s+'" trong thông số: '+m)
        if pg.evaluate("document.activeElement.id")!='fbT':k('không focus ô nhập')
        if pg.evaluate("parseFloat(getComputedStyle(document.getElementById('fbT')).fontSize)")<16:k('chữ ô nhập < 16px')
        if pg.evaluate("(()=>{const r=document.getElementById('fbD').getBoundingClientRect();return r.right>innerWidth+1||r.left<-1||document.getElementById('fbD').scrollWidth>document.getElementById('fbD').clientWidth+1})()"):k('drawer tràn ngang')
        pg.click('#fbGo');pg.wait_for_timeout(100)
        if 'Chưa có nội dung' not in pg.text_content('#fbS'):k('gửi rỗng không báo')
        pg.fill('#fbT','Thử góp ý');pg.evaluate("window.__fbMode=503");pg.click('#fbGo');pg.wait_for_timeout(300)
        if 'Chưa gửi được' not in pg.text_content('#fbS') or pg.input_value('#fbT')!='Thử góp ý' or not pg.is_visible('#fbD'):k('gửi lỗi không giữ chữ hoặc không báo')
        pg.evaluate("window.__fbMode=200");pg.click('#fbGo');pg.wait_for_timeout(400)
        if pg.is_visible('#fbD'):k('gửi đạt nhưng drawer còn mở')
        if '#201' not in (pg.text_content('body') or ''):k('không báo số issue')
        sent=pg.evaluate("window.__fb");
        if not sent or sent[-1]['text']!='Thử góp ý' or sent[-1]['meta']['muc'][:3]!='2.5':k('dữ liệu gửi sai: '+str(sent[-1:] ))
        pg.click('#fbBtn');pg.wait_for_timeout(150);pg.keyboard.press('Escape');pg.wait_for_timeout(150)
        if pg.is_visible('#fbD'):k('Esc không đóng')
        pg.click('#fbBtn');pg.wait_for_timeout(150);pg.screenshot(path=_o.path.join(OUT,'shots',f'fb-{w}.png'));pg.keyboard.press('Escape')
        if errs:k('lỗi JS '+str(errs))
        print(w,[x for x in bad if x.startswith(str(w))])
    c=b.new_context(viewport={'width':384,'height':719},has_touch=True,is_mobile=True);c.add_init_script(INIT);pg=c.new_page();pg.goto(T+'#s2-5');pg.wait_for_timeout(300)
    pg.click('#fbBtn');pg.fill('#fbT','Thử mở sớm');pg.wait_for_timeout(2500);pg.click('#fbGo');pg.wait_for_timeout(300)
    sent=pg.evaluate("window.__fb")
    if not sent or sent[-1]['meta']['muc'][:3]!='2.5':bad.append('384: mở sớm rồi gửi, mục ghi sai: '+str(sent[-1]['meta']['muc'] if sent else None))
    for w in (761,780,820,860):
        pg=b.new_page(viewport={'width':w,'height':800});pg.goto(T);pg.wait_for_timeout(700)
        if pg.evaluate("(()=>{const r=document.getElementById('fbBtn').getBoundingClientRect(),n=document.querySelector('nav.top .wrap').getBoundingClientRect();return r.right>n.right+1||document.documentElement.scrollWidth>innerWidth})()"):bad.append(f'{w}: nút Góp ý lấn ra ngoài thanh trên')
    print(bad)
