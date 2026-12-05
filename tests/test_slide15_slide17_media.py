from pathlib import Path
from playwright.sync_api import sync_playwright
import re, mimetypes, json
root=Path(__file__).parents[1]/'app/src/main/assets'
html=(root/'index.html').read_text(encoding='utf8')
html=html.replace('<head>', '<head><base href="https://assets-kampung.test/">',1)
base='https://assets-kampung.test/'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--autoplay-policy=no-user-gesture-required','--no-sandbox','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':1280,'height':720})
 errors=[];media_requests=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 def handle(route):
  path=route.request.url.split(base,1)[-1].split('?',1)[0]
  candidate=(root/path).resolve()
  if not candidate.is_file() or not candidate.is_relative_to(root):
   return route.fulfill(status=404,body=b'Not found')
  if candidate.name=='full.mp4' or candidate.name=='level1.mp4':
   return route.abort()
  if candidate.suffix=='.mp4':media_requests.append(path)
  file_length=candidate.stat().st_size
  requested=route.request.headers.get('range')
  if requested:
   mt=re.match(r'bytes=(\d+)-(\d*)',requested)
   if mt:
    first=int(mt.group(1));last=min(file_length-1,int(mt.group(2)) if mt.group(2) else file_length-1)
    with candidate.open('rb') as f:f.seek(first);content=f.read(last-first+1)
    return route.fulfill(status=206,headers={'Content-Range':f'bytes {first}-{last}/{file_length}','Accept-Ranges':'bytes','Content-Length':str(len(content)), 'Content-Type':'video/mp4' if candidate.suffix=='.mp4' else 'application/octet-stream'},body=content)
  return route.fulfill(status=200,content_type={'.mp4':'video/mp4','.jpg':'image/jpeg','.png':'image/png','.wav':'audio/wav','.m4a':'audio/mp4','.html':'text/html'}.get(candidate.suffix,'application/octet-stream'),body=candidate.read_bytes())
 page.route('https://assets-kampung.test/**',handle)
 page.set_content(html,wait_until='domcontentloaded',timeout=30000)
 page.wait_for_function('!!window.KampungTahu')
 page.evaluate("() => {level1Active=false;level1Player.style.display='none';go('lv2_process');}")
 page.wait_for_function("lv2Video.readyState>=2 && lv2Video.currentTime>0 && !lv2Video.paused",timeout=30000)
 print('LIVE Slide15',page.evaluate('()=>({scene,playing,waiting,current:lv2Video.currentTime,duration:lv2Video.duration,pausedMain:video.paused,src:lv2Video.currentSrc,hold:hold.style.display})'))
 # accelerate real playback near clip end.
 page.evaluate('lv2Video.currentTime=54.23')
 page.wait_for_function('KampungTahu.getState().waiting',timeout=15000)
 print('Slide15 HELD',page.evaluate('()=>({scene,waiting,hold:hold.style.display,pausedMain:video.paused,pausedClip:lv2Video.paused})'))
 # Click topNav next after full process; no old invisible bottom-right needed.
 page.evaluate("() => navClick('lanjut')")
 page.wait_for_function("scene==='lv2_quiz' && lv2Video.readyState>=2 && lv2Video.currentTime>0 && !lv2Video.paused",timeout=30000)
 page.screenshot(path='/mnt/data/Pratinjau_Level2_Latar_Desa_Dalam_Game.png')
 print('LIVE Slide17',page.evaluate('()=>({scene,playing,current:lv2Video.currentTime,duration:lv2Video.duration,pausedMain:video.paused,src:lv2Video.currentSrc,background:hold.style.display,voiceReady:lv2QuizNarration.readyState,voicePlaying:!lv2QuizNarration.paused,voiceSrc:lv2QuizNarration.currentSrc})'))
 assert page.evaluate("hold.style.display==='block'"),'Quiz background unexpectedly hidden'
 page.wait_for_function('lv2QuizNarration.currentTime>0.1 && !lv2QuizNarration.paused',timeout=10000)
 print('ORIGINAL VOICE PLAYING',page.evaluate('()=>({time:lv2QuizNarration.currentTime,duration:lv2QuizNarration.duration,src:lv2QuizNarration.currentSrc})'))
 page.evaluate('lv2Video.currentTime=4.4')
 page.wait_for_function("scene==='lv2_quiz' && waiting",timeout=15000)
 print('Slide17 HELD',page.evaluate('()=>({scene,waiting,hold:hold.style.display,pausedMain:video.paused,pausedClip:lv2Video.paused})'))
 # Use screenshots only when manually requested; no artifacts required in automated regression.
 # check numbers drawn at the updated circles
 for index in [0,3,1,5,2,4]:
  box=[(176,190),(176,466),(620,190),(1029,466),(1029,190),(620,466)][[0,3,1,5,2,4].index(index)] if False else [(382,394),(642,394),(895,394),(382,611),(642,611),(895,611)][index]
  page.evaluate('p=>KampungTahu.tap(p[0],p[1])',list(box))
 page.wait_for_function("scene==='lv2_yes'",timeout=10000)
 print('Slide17 GRADED',page.evaluate('KampungTahu.getState().scene'))
 assert page.evaluate('lv2QuizNarration.paused && lv2QuizNarration.currentTime===0'), 'Narasi must stop when leaving the quiz'
 # Existing original sound toggle also mutes narration while the game remains interactive.
 page.evaluate("() => {go('lv2_quiz');toggleSound();}")
 assert page.evaluate('lv2QuizNarration.muted===!soundEnabled'), 'Voice mute is out of sync'
 page.evaluate('toggleSound()')
 assert page.evaluate('lv2QuizNarration.muted===!soundEnabled'), 'Voice unmute is out of sync'
 print('VOICE STOPS ON RESULT AND FOLLOWS MUTE BUTTON')
 print('media requests:',media_requests)
 assert not errors,errors
 b.close()
