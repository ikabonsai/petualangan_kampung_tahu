"""Regression check: WAV calls from Level 2–5/END, with identical gameplay navigation.
Does not claim actual loudspeaker playback on an Android device.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
HTML=(Path(__file__).parents[1]/'app/src/main/assets/index.html').read_text(encoding='utf-8')
seen=[]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--autoplay-policy=no-user-gesture-required','--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':720})
    errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.set_content(HTML,wait_until='domcontentloaded')
    page.wait_for_function('!!window.KampungTahu')
    # Audio.play() stub captures the actual requested path without relying on local
    # speaker hardware or browser file:// policies; normal game behavior untouched.
    page.evaluate("""() => {
       window.__calledSfx=[];
       HTMLMediaElement.prototype.play=function(){
          if(this.tagName==='AUDIO')window.__calledSfx.push(this.src);
          return Promise.resolve();
       };
    }""")
    count=0
    def ready(scene):
        page.evaluate("scene=>{KampungTahu.go(scene);KampungTahu.debugPause()}",scene)
    def tap(x,y,expected,scene=None):
        global count
        before=page.evaluate('window.__calledSfx.length')
        page.evaluate('p=>KampungTahu.tap(p[0],p[1])',[x,y])
        after=page.evaluate('window.__calledSfx')
        st=page.evaluate('KampungTahu.getState()')
        if expected is not None:
            assert len(after)==before+1,(x,y,expected,before,after,st)
            assert after[-1].endswith('level1/sfx/'+expected+'.wav'),(expected,after[-1])
            assert st['lastEffect']==expected,st
        else:
            assert len(after)==before,(after,before)
        if scene:assert st['scene']==scene,st
        count+=1

    # Source buttons and main map
    for a,(x,y),sound,b in [
        ('intro',(1195,600),'panah','title'),
        ('title',(640,620),'mulai','objectives'),
        ('objectives',(1170,625),'panah','roadmap'),
        ('lv2_intro',(640,600),'mulai','lv2_process'),
                ('lv3_intro',(644,649),'lanjutkan','lv3_demo'),
        ('lv3_demo',(642,650),'lanjutkan','lv3_quiz'),
        ('lv4_intro',(737,594),'mulai','lv4_continue'),
        ('lv4_continue',(649,598),'lanjutkan','lv4_quiz'),
    ]:
        ready(a);tap(x,y,sound,b)
    # Slide15: no invisible lower-right continue control; the existing green top arrow is used.
    ready('lv2_process')
    page.evaluate('level1Active=false')  # simulate completed intro/player; toolbar belongs to parent game
    before=page.evaluate('window.__calledSfx.length')
    page.evaluate("navClick('lanjut')")
    assert page.evaluate('KampungTahu.getState().scene')=='lv2_quiz'
    assert page.evaluate('window.__calledSfx.length')==before+1
    assert page.evaluate('window.__calledSfx.at(-1)').endswith('lanjutkan.wav')
    ready('lv1_yes');tap(650,630,'bintang','map1')
    ready('map1');tap(660,640,'mulai','lv2_intro')
    ready('map1');tap(390,330,'mulai','lv2_intro')

    # Level 2 six-step ordering: 5 touches, then graded result.
    points=[(382,394),(642,394),(895,394),(382,611),(642,611),(895,611)]
    ready('lv2_quiz')
    for j in [0,3,1,5,2,4]:tap(*points[j],'sring','lv2_quiz')
    page.wait_for_timeout(260)
    assert page.evaluate('KampungTahu.getState().scene')=='lv2_yes'
    assert page.evaluate('window.__calledSfx.at(-1)').endswith('/benar.wav')
    ready('lv2_yes');tap(960,630,'bintang','map2')
    ready('lv2_quiz')
    for j in [0,1,2,3,4,5]:tap(*points[j],'sring','lv2_quiz')
    page.wait_for_timeout(260)
    assert page.evaluate('KampungTahu.getState().scene')=='lv2_no'
    assert page.evaluate('window.__calledSfx.at(-1)').endswith('/salah.wav')
    ready('lv2_no');tap(850,600,'ulangi','lv2_quiz')
    ready('lv2_no');tap(1210,65,'panah','map2')

    # Level 3: 5 white + 4 yellow draggable tofu; permanent examples stay in trays.
    def drag_level3(start,end,index,effect):
        before=page.evaluate('window.__calledSfx.length')
        page.evaluate('p=>KampungTahu.level3DragStart(p[0],p[1],77)',start)
        page.evaluate('p=>KampungTahu.level3DragMove(p[0],p[1],77)',end)
        page.evaluate('p=>KampungTahu.level3DragEnd(p[0],p[1],77)',end)
        sounds=page.evaluate('window.__calledSfx')
        assert len(sounds)==before+2,(index,sounds[before:])
        assert sounds[-2].endswith('/sring.wav') and sounds[-1].endswith('/'+effect+'.wav'),sounds
    ready('lv3_quiz');drag_level3([624,345],[950,585],'white wrong','salah')
    page.wait_for_timeout(350)
    assert not page.evaluate('KampungTahu.getState().lv3Pieces.putih_2.placed')
    for n,source in enumerate([(132,346),(624,345),(1238,431),(1237,542),(41,612)],start=1):
        drag_level3(list(source),[395,585],'white '+str(n),'benar')
        assert page.evaluate('(n)=>KampungTahu.getState().lv3Pieces["putih_"+n].placed',n)
    for n,source in enumerate([(59,347),(44,559),(682,649),(1174,431)],start=1):
        drag_level3(list(source),[955,585],'yellow '+str(n),'benar')
        assert page.evaluate('(n)=>KampungTahu.getState().lv3Pieces["kuning_"+n].placed',n)
    page.wait_for_timeout(1010)
    assert page.evaluate('KampungTahu.getState().scene')=='lv3_yes'
    ready('lv3_yes');tap(900,610,'bintang','map3')
    # Old wrong-result scene still available but wrong drops return piece, not scene.
    ready('lv3_no');tap(900,600,'ulangi','lv3_quiz')
    # Level 4: green circle/check on correct; red circle/X on wrong and reset.
    # No 'Lihat Jawaban' control; both correct trigger HEBAT automatically.
    ready('lv4_quiz');tap(950,280,'benar','lv4_quiz');tap(450,520,'benar','lv4_quiz')
    assert sorted(page.evaluate('KampungTahu.getState().lv4Correct'))==[2,3]
    page.wait_for_timeout(980)
    assert page.evaluate('KampungTahu.getState().scene')=='lv4_yes'
    ready('lv4_yes');tap(990,600,'bintang','map4')
    ready('lv4_quiz');tap(650,280,'salah','lv4_quiz')
    assert page.evaluate('KampungTahu.getState().lv4WrongIndex')==1
    page.wait_for_timeout(850)
    assert page.evaluate('KampungTahu.getState().lv4WrongIndex')==-1
    tap(840,545,'salah','lv4_quiz')
    ready('lv4_no');tap(900,600,'ulangi','lv4_quiz') # legacy source scene preserved

    # Level 5: correct answers draw permanent green paths to the soybean bowl;
    # incorrect answers draw temporary red paths + wrong sound. No submit button.
    ready('lv5_quiz');tap(150,265,'salah','lv5_quiz')
    assert page.evaluate('KampungTahu.getState().lv5WrongIndex')==0
    page.wait_for_timeout(1880)
    assert page.evaluate('KampungTahu.getState().lv5WrongIndex')==-1
    for x,y in [(380,140),(380,430),(850,420),(145,575),(1100,565)]:
        tap(x,y,'benar','lv5_quiz')
    assert sorted(page.evaluate('KampungTahu.getState().lv5Correct'))==[1,5,6,7,9]
    page.wait_for_timeout(1150)
    assert page.evaluate('KampungTahu.getState().scene')=='lv5_yes'
    ready('lv5_yes');tap(960,600,'bintang','ending')
    ready('ending');tap(650,500,'sring','map4')
    # The old failure scene remains available as video history but is not
    # reached by incorrect clicks in the redesigned Level 5.
    ready('lv5_no');tap(900,600,'ulangi','lv5_quiz')
    ready('lv5_quiz');tap(630,590,None,'lv5_quiz')  # center clue has no action

    # Source-original mute icon on map and turn sound on again.
    ready('map4')
    tap(1200,60,'panah','map4')
    assert not page.evaluate('KampungTahu.getState().soundEnabled')
    tap(640,650,None,'ending')  # muted button still works
    ready('map4')
    tap(1200,60,'sring','map4')
    assert page.evaluate('KampungTahu.getState().soundEnabled')
    page.evaluate('KampungTahu.go("ending")')
    before=page.evaluate('window.__calledSfx.length')
    page.evaluate('KampungTahu.debugPause()') # Finale fanfare on video completion.
    assert page.evaluate('window.__calledSfx.length') == before+1
    assert page.evaluate('window.__calledSfx.at(-1)').endswith('benar.wav')
    assert not errors,errors
    print(f'PASS {count} touch actions plus ending fanfare; 8 WAV routes, mute/unmute, navigation and retry')
    browser.close()
