from pathlib import Path
from playwright.sync_api import sync_playwright
html=(Path(__file__).parents[1]/'app/src/main/assets/index.html').read_text()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--autoplay-policy=no-user-gesture-required','--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':720})
 errors=[]
 page.on('pageerror',lambda error: errors.append(str(error)))
 page.set_content(html,wait_until='domcontentloaded',timeout=40000)
 page.wait_for_function('window.KampungTahu',timeout=10000)
 def check(label, expected):
  obj=page.evaluate('KampungTahu.getState()')
  assert obj['scene']==expected,(label,obj)
  print('PASS',label,obj['scene'])
 def fake_ready(s):
  page.evaluate('name=>{KampungTahu.go(name);KampungTahu.debugPause()}',s)
 # Level1 true
 fake_ready('lv1_quiz'); page.evaluate('KampungTahu.tap(415,450)'); page.evaluate('KampungTahu.tap(1030,635)');check('L1 benar','lv1_yes')
 fake_ready('lv1_yes');page.evaluate('KampungTahu.tap(630,650)');check('L1 map','map1')
 fake_ready('lv1_quiz');page.evaluate('KampungTahu.tap(690,450)');page.evaluate('KampungTahu.tap(1000,630)');check('L1 salah','lv1_no')
 fake_ready('lv1_no');page.evaluate('KampungTahu.tap(880,600)');check('L1 coba lagi','lv1_quiz')
 # LV2 order
 fake_ready('lv2_quiz')
 for i in [0,3,1,5,2,4]:
  box=page.evaluate('(i)=>({x:[382,642,895,382,642,895][i],y:i<3?394:611})',i)
  page.evaluate('p=>KampungTahu.tap(p.x,p.y)',box)
 page.wait_for_timeout(260)
 check('L2 urutan benar','lv2_yes')
 fake_ready('lv2_quiz')
 for i in [0,1,2,3,4,5]:
  box=page.evaluate('(i)=>({x:[382,642,895,382,642,895][i],y:i<3?394:611})',i)
  page.evaluate('p=>KampungTahu.tap(p.x,p.y)',box)
 page.wait_for_timeout(260)
 check('L2 urutan salah','lv2_no')
 # Level3: examples remain in the original trays; 5 white + 4 yellow are draggable.
 fake_ready('lv3_quiz')
 page.evaluate('KampungTahu.tap(420,615)')
 check('L3 ketuk tidak menjawab','lv3_quiz')
 page.evaluate('()=>{KampungTahu.level3DragStart(624,345,11);KampungTahu.level3DragMove(955,585,11);KampungTahu.level3DragEnd(955,585,11)}')
 page.wait_for_timeout(360)
 assert not page.evaluate('KampungTahu.getState().lv3Pieces.putih_2.placed')
 white=[(132,346),(624,345),(1238,431),(1237,542),(41,612)]
 yellow=[(59,347),(44,559),(682,649),(1174,431)]
 for i,(x,y) in enumerate(white):
  page.evaluate('([x,y,i])=>{let id=20+i;KampungTahu.level3DragStart(x,y,id);KampungTahu.level3DragMove(390,575,id);KampungTahu.level3DragEnd(390,575,id)}',[x,y,i])
  assert page.evaluate('(i)=>KampungTahu.getState().lv3Pieces["putih_"+i].placed',i+1)
 for i,(x,y) in enumerate(yellow):
  page.evaluate('([x,y,i])=>{let id=40+i;KampungTahu.level3DragStart(x,y,id);KampungTahu.level3DragMove(970,585,id);KampungTahu.level3DragEnd(970,585,id)}',[x,y,i])
  assert page.evaluate('(i)=>KampungTahu.getState().lv3Pieces["kuning_"+i].placed',i+1)
 assert len(page.evaluate('Object.keys(KampungTahu.getState().lv3Pieces)'))==9
 page.wait_for_timeout(1040)
 check('L3 sembilan tahu benar','lv3_yes')
 # Level4: direct feedback, no 'Lihat Jawaban' button.
 fake_ready('lv4_quiz');page.evaluate('KampungTahu.tap(950,280)');page.evaluate('KampungTahu.tap(450,520)')
 assert sorted(page.evaluate('KampungTahu.getState().lv4Correct'))==[2,3]
 page.wait_for_timeout(980);check('L4 dua jawaban benar otomatis','lv4_yes')
 fake_ready('lv4_quiz');page.evaluate('KampungTahu.tap(650,290)')
 assert page.evaluate('KampungTahu.getState().lv4WrongIndex')==1
 page.wait_for_timeout(850)
 assert page.evaluate('KampungTahu.getState().lv4WrongIndex')==-1
 check('L4 salah kembali tanpa pindah scene','lv4_quiz')
 # Level5 – five soybean-derived foods, dynamic green/red lines, no button.
 fake_ready('lv5_quiz')
 page.evaluate('KampungTahu.tap(150,265)')
 assert page.evaluate('KampungTahu.getState().lv5WrongIndex')==0
 page.wait_for_timeout(1880)
 assert page.evaluate('KampungTahu.getState().lv5WrongIndex')==-1
 for x,y in [(380,140),(380,430),(850,420),(145,575),(1100,565)]:
  page.evaluate('p=>KampungTahu.tap(p[0],p[1])',[x,y])
 assert sorted(page.evaluate('KampungTahu.getState().lv5Correct'))==[1,5,6,7,9]
 page.wait_for_timeout(1170)
 check('L5 lima jawaban benar otomatis','lv5_yes')
 # Finish
 fake_ready('lv5_yes');page.evaluate('KampungTahu.tap(975,615)');check('Ending','ending')
 assert not errors, errors
 print('All game logic checks passed')
 b.close()
