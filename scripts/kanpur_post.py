import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
LT="https://www.latestly.com/india/news/kanpur-over-250-paan-and-chaat-sellers-small-vendors-rag-pickers-turn-millionaires-by-evading-income-tax-and-gst-reveals-it-probe-2670501.html"
pass
s=s.replace('New Delhi · Sun, 6 Dec 2026','Kanpur Special · Sun, 6 Dec 2026')
s=s.replace('● Latest Edition','● Special Report',1)
s=s.replace('>Crorepatis on the Streets of Kanpur: Thela by Day, Tycoon by Deed</a></h2>','><span class="kl1"><span class="kcr">Crorepatis</span> on the Streets of <span class="kkn">Kanpur</span></span><span class="kl2">Thela by Day, Tycoon by Deed</span></a></h2>',1)
css='''
/* Kanpur special: very bold lead banner */
.p4ban h2{font-size:33px!important;line-height:1.12!important;margin-top:6px!important;font-weight:900!important;letter-spacing:-.015em}
.p4ban h2 .kcr{color:#fff;background:#D2232A;padding:0 8px 3px;border-radius:4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.p4ban h2 .kkn{color:#1B3A7A}
.p4ban h2 .kl1,.p4ban h2 .kl2{display:block;white-space:nowrap}
.p4ban h2 .kl2{font-size:37px;color:#1A1A1A;margin-top:3px}
.p4ban h2 .kcr{padding:0 7px 2px!important}
.p4ban .p4k{font-size:9.4px}
.p4fb{grid-template-columns:minmax(0,.46fr) minmax(0,1.54fr)!important;gap:12px!important}
.p4r2 h2{font-size:17.5px!important}
.p4fb .copy{padding-left:12px!important}

'''
i=s.rfind('</style>',0,s.index('<body'))
s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read()
s=s.replace('href="/archive/"','href="https://pringital.com/archive/"').replace('href="/"','href="https://pringital.com/"')
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read()
js='''<script id="kanpurFitHeadline">{const fitH=()=>{const h=document.querySelector('.p4c > .p4ban h2');if(!h)return;const W=h.clientWidth-4;for(const l of h.querySelectorAll('.kl1,.kl2')){l.style.display='inline-block';let fs=parseFloat(getComputedStyle(l).fontSize);for(let i=0;i<4;i++){const w=l.scrollWidth;if(!w)break;fs=fs*W/w;l.style.fontSize=fs+'px'}l.style.display='block'}};const go=()=>{fitH();setTimeout(fitH,400)};window.addEventListener('load',go);(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(()=>setTimeout(fitH,50))}</script>'''
if 'kanpurFitHeadline' not in s:
    i=s.rindex('</body>'); s=s[:i]+js+s[i:]
open(p,'w',encoding='utf-8').write(s)
