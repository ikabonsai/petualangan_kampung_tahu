"""Original 1280x720 button hotspot regression for Lv 3, 4 and Lv 5.
The UI is loaded in memory because local-file navigation is restricted in QA.
"""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).parents[1]
HTML=(ROOT/'app/src/main/assets/index.html').read_text(encoding='utf-8')
scenes=json.loads((ROOT/'app/src/main/assets/scenes.json').read_text())
assert scenes['lv3_demo']['then']=='wait',scenes['lv3_demo']
assert scenes['lv5_intro']['then']=='lv5_quiz',scenes['lv5_intro']
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':1280,'height':720})
    errors=[]
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.set_content(HTML,wait_until='domcontentloaded')
    page.wait_for_function('!!window.KampungTahu')
    page.evaluate("() => {level1Player.style.display='none';level1Active=false}")
    page.evaluate('''() => {
      window.__sounds=[];
      HTMLMediaElement.prototype.play=function(){
        if(this.tagName==='AUDIO')window.__sounds.push(this.src);
        return Promise.resolve();
      };
    }''')
    def freeze(name):
        page.evaluate("name=>{KampungTahu.go(name);KampungTahu.debugPause()}",name)
        assert page.evaluate('KampungTahu.getState().scene')==name
    def state():return page.evaluate('KampungTahu.getState()')
    def tap(x,y):
        # True pointer click through #touch, not only internal tap() calls.
        page.mouse.click(x,y)
    # Correct button centers from source frames.
    cases=[
      ('lv3_intro',(644,646),'lv3_demo','lanjutkan'),
      ('lv3_demo',(644,648),'lv3_quiz','lanjutkan'),
      ('lv4_intro',(733,591),'lv4_continue','mulai'),
      ('lv4_continue',(640,601),'lv4_quiz','lanjutkan'),
    ]
    for before,xy,after,sound in cases:
        freeze(before)
        before_count=page.evaluate('window.__sounds.length')
        tap(*xy)
        got=state()
        assert got['scene']==after,(before,xy,got)
        sounds=page.evaluate('window.__sounds')
        assert len(sounds)==before_count+1,(before,sounds[before_count:])
        assert sounds[-1].endswith('/'+sound+'.wav'),sounds[-1]
        print('PASS real click',before,'->',after,'at',xy,'SFX',sound)
    # Wrong old empty bottom-right area cannot navigate.
    for before in ['lv3_intro','lv3_demo','lv4_intro','lv4_continue']:
        freeze(before)
        tap(1160,648)
        assert state()['scene']==before,(before,state())
        print('PASS corner ignored',before)
    # Support pressing the visible button during the video, before it freezes.
    for before,xy,after,sound in cases[:3]:
        page.evaluate('name=>KampungTahu.go(name)',before)
        tap(*xy)
        assert state()['scene']==after,(before,state())
        print('PASS during playback',before,'->',after)
    # No invisible Level 5 button was invented; its source plays into the quiz.
    freeze('lv5_intro')
    tap(1160,645)
    assert state()['scene']=='lv5_intro'
    print('PASS Level 5 no phantom lower-right hotspot; automatic Level 5 transition retained')
    assert not errors,errors
    browser.close()
print('All original-button hotspot checks passed.')
