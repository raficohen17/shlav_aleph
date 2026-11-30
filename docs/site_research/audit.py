"""audit.py <site_dir> : objective browser checks, printed as JSON (lower is better unless noted)."""
import json, random, shutil, subprocess, sys, tempfile, time, urllib.request, websocket
site=sys.argv[1]; port=random.randint(9300,9900); d=tempfile.mkdtemp()
p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new',f'--remote-debugging-port={port}',f'--user-data-dir={d}','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
JS=r'''(()=>{const lum=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
const cv=document.createElement('canvas');cv.width=cv.height=1;const cx=cv.getContext('2d',{willReadFrequently:true});
const px=(s)=>{cx.clearRect(0,0,1,1);cx.fillStyle=s;cx.fillRect(0,0,1,1);const q=cx.getImageData(0,0,1,1).data;return [q[0],q[1],q[2],q[3]/255]};
const bg=e=>{let st=[];for(;e;e=e.parentElement){const c=px(getComputedStyle(e).backgroundColor);if(c[3]>0){st.push(c);if(c[3]>=1)break}}let o=[255,255,255];for(const c of st.reverse())o=o.map((v,i)=>v*(1-c[3])+c[i]*c[3]);return o};
const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'&&!e.closest('svg,[hidden],details:not([open])>:not(summary)')};
const bad=[];for(const e of document.querySelectorAll('body *')){if(!vis(e)||e.disabled)continue;if(![...e.childNodes].some(n=>n.nodeType===3&&n.data.trim()))continue;const cs=getComputedStyle(e);const f=px(cs.color),b=bg(e);const a=lum(f),z=lum(b);const r=(Math.max(a,z)+.05)/(Math.min(a,z)+.05);const big=parseFloat(cs.fontSize)>=24||(parseFloat(cs.fontSize)>=18.66&&+cs.fontWeight>=700);if(r<(big?3:4.5))bad.push([(e.className||e.tagName)+':'+e.textContent.trim().slice(0,18),+r.toFixed(2)])}
const small=[...document.querySelectorAll('a.btn,a.chip,a.track,a.pick-btn,button,summary,label.instant,ol.opts li,.fig-opts .fo')].filter(vis).filter(e=>!e.closest('.example')).filter(e=>e.getBoundingClientRect().height<44);
const uniq=a=>[...new Map(a.map(x=>[x[0].split(':')[0],x])).values()];
const h=document.querySelector('#run-title');
return {overflowX:document.documentElement.scrollWidth-WIDTH,height:document.documentElement.scrollHeight,lowContrast:bad.length,lowContrastKinds:uniq(bad).slice(0,6),smallTargets:small.length,smallKinds:[...new Set(small.map(e=>e.tagName+'.'+e.className))].slice(0,6),titleCut:h&&vis(h)?h.scrollWidth>h.clientWidth:null,bar:(document.querySelector('.bar')||{offsetHeight:0}).offsetHeight}})()'''
ANCH=r'''(async()=>{const out={};for(const id of ['g2a','g2b','g3b','g6','about']){const el=document.getElementById(id);if(!el)continue;location.hash='';await new Promise(r=>setTimeout(r,80));location.hash=id;await new Promise(r=>setTimeout(r,350));const tb=document.querySelector('.topbar');const h=el.matches('h2')?el:el.querySelector('h2');out[id]=Math.round(h.getBoundingClientRect().top-(tb?tb.getBoundingClientRect().bottom:0))}return out})()'''
try:
    for _ in range(100):
        try: page=[t for t in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if t['type']=='page'][0];break
        except Exception: time.sleep(.15)
    ws=websocket.create_connection(page['webSocketDebuggerUrl'],suppress_origin=True); n=[0]
    def send(m,**k):
        n[0]+=1; ws.send(json.dumps({'id':n[0],'method':m,'params':k}))
        while True:
            r=json.loads(ws.recv())
            if r.get('id')==n[0]: return r.get('result',{})
    ev=lambda js: send('Runtime.evaluate',expression=js,returnByValue=True,awaitPromise=True).get('result',{}).get('value')
    send('Page.enable'); res={}
    done="window.confirm=()=>true;document.querySelectorAll('#paper ol.opts').forEach((o,i)=>{if(i%3){const l=o.querySelector('li');l&&l.click()}});document.getElementById('submit').click();"
    for scheme in ('light','dark'):
        send('Emulation.setEmulatedMedia',features=[{'name':'prefers-color-scheme','value':scheme}])
        for w in ((390,360,1280) if scheme=='light' else (390,)):
            send('Emulation.setDeviceMetricsOverride',width=w,height=844,deviceScaleFactor=1,mobile=w<600)
            for nm,u,js in (('home','index.html',''),('picker','quiz.html',''),('g2a','quiz.html#test-1',''),('g3b','quiz.html#test-g3b1',''),('g6','quiz.html#test-g6t1',''),('res','quiz.html#test-g6t1',done),('onlywrong','quiz.html#test-g3b1',done+"var c=document.getElementById('only-wrong');c&&c.click();")):
                send('Page.navigate',url='about:blank'); time.sleep(.15); send('Page.navigate',url=f'file://{site}/{u}'); time.sleep(1.6)
                ev('try{localStorage.clear()}catch(e){}')
                if js: ev(js); time.sleep(.5)
                res[f'{scheme}{w}-{nm}']=ev(JS.replace('WIDTH',str(w)))
                if nm=='home' and scheme=='light' and w<1000: res[f'anchors{w}']=ev(ANCH)
    print(json.dumps(res,ensure_ascii=False))
finally: p.kill(); shutil.rmtree(d,ignore_errors=True)
