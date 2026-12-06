"""Swap device text-to-speech for a pre-recorded natural-voice MP3 (tune + news + tune).
Usage: kanpur_audio.py page|bulletin FILE AUDIO_SRC"""
import sys,re
mode,p,src=sys.argv[1:4]
s=open(p,encoding='utf-8').read()
if mode=='page':
    s=re.sub(r'<script src="/assets/js/listen.js"[^>]*></script>\s*','',s)
    js='''<script id="pnAudioPlayer">{const SRC=%r;let a=null,bar=null;
const fmt=t=>{t=Math.max(0,t|0);return (t/60|0)+':'+String(t%%60).padStart(2,'0')};
const ui=()=>{if(bar)return;const st=document.createElement('style');st.textContent='.pnp{position:fixed;left:50%%;transform:translateX(-50%%);bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:60;display:flex;align-items:center;gap:10px;width:min(560px,calc(100%% - 24px));padding:10px 12px;border-radius:14px;background:#0E2350;color:#fff;box-shadow:0 10px 30px rgba(0,0,0,.35);font:600 13px/1.3 Montserrat,system-ui,sans-serif}.pnp button{flex:none;width:40px;height:40px;border-radius:50%%;border:0;cursor:pointer;background:#D2232A;color:#fff;font-size:16px}.pnp .x{background:transparent;border:1px solid rgba(255,255,255,.4);width:34px;height:34px}.pnp .m{flex:1;min-width:0;display:flex;flex-direction:column;gap:6px}.pnp .t{display:flex;justify-content:space-between;font-size:11px;letter-spacing:.06em;text-transform:uppercase}.pnp .r{height:5px;border-radius:3px;background:rgba(255,255,255,.2);overflow:hidden;cursor:pointer}.pnp .r i{display:block;height:100%%;width:0;background:#F3C969}';document.head.appendChild(st);
bar=document.createElement('div');bar.className='pnp';bar.innerHTML='<button type="button" class="pp" aria-label="Pause">❚❚</button><div class="m"><div class="t"><b>Pringital News bulletin</b><span class="tm">0:00</span></div><div class="r"><i></i></div></div><button type="button" class="x" aria-label="Close">✕</button>';document.body.appendChild(bar);
bar.querySelector('.pp').onclick=()=>{a.paused?a.play():a.pause()};bar.querySelector('.x').onclick=()=>{a.pause();a.currentTime=0;bar.hidden=true};
bar.querySelector('.r').onclick=e=>{const r=e.currentTarget.getBoundingClientRect();if(a.duration)a.currentTime=a.duration*(e.clientX-r.left)/r.width}};
const start=()=>{if(!a){a=new Audio(SRC);a.preload='auto';a.addEventListener('timeupdate',()=>{if(!bar)return;bar.querySelector('.r i').style.width=(a.duration?100*a.currentTime/a.duration:0)+'%%';bar.querySelector('.tm').textContent=fmt(a.currentTime)+' / '+fmt(a.duration||0)});a.addEventListener('play',()=>{bar&&(bar.querySelector('.pp').textContent='❚❚')});a.addEventListener('pause',()=>{bar&&(bar.querySelector('.pp').textContent='▶')})}
ui();bar.hidden=false;a.currentTime=0;const pr=a.play();if(pr&&pr.catch)pr.catch(()=>{bar.querySelector('.pp').textContent='▶'})};
document.addEventListener('click',e=>{const l=e.target.closest('a');if(!l)return;const h=l.getAttribute('href')||'';if(/bulletin/.test(h)&&!/^https?:/.test(h)){e.preventDefault();start()}},true);
if(location.hash==='#listen'){start()}}</script>'''%src
    if 'pnAudioPlayer' not in s:
        i=s.rindex('</body>'); s=s[:i]+js+s[i:]
else:
    new='''<section class="player" aria-label="Audio bulletin">
    <div class="prow">
      <button class="play" id="pnplay" type="button" aria-label="Play the bulletin"><svg id="pnico" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z" fill="#fff"/></svg></button>
      <div class="pmeta"><strong>Listen to today’s bulletin</strong><span id="pnstatus">About 3½ minutes · news starts right after the signature tune</span></div>
    </div>
    <audio id="pnaudio" src="%s" preload="auto" controls style="width:100%%"></audio>
  </section>'''%src
    s=re.sub(r'<section class="player".*?</section>',new,s,count=1,flags=re.S)
    js='''<script id="pnBulletinAudio">{const a=document.getElementById('pnaudio'),b=document.getElementById('pnplay'),ic=document.getElementById('pnico');const P='<path d="M7 4l13 8-13 8z" fill="#fff"/>',Q='<path d="M6 4h4v16H6zM14 4h4v16h-4z" fill="#fff"/>';b.onclick=()=>{a.paused?a.play():a.pause()};a.addEventListener('play',()=>ic.innerHTML=Q);a.addEventListener('pause',()=>ic.innerHTML=P);}</script>'''
    if 'pnBulletinAudio' not in s:
        i=s.rindex('</body>'); s=s[:i]+js+s[i:]
    # neutralise the old speech player script if it looks for removed ids
    s=s.replace("document.getElementById('play')","(document.getElementById('play')||document.createElement('button'))")
open(p,'w',encoding='utf-8').write(s)
