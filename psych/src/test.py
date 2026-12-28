import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright as P
import subprocess,time,shutil,os
shutil.rmtree('/tmp/w3',ignore_errors=True);os.makedirs('/tmp/w3')
subprocess.run('cd ../.. && git archive HEAD --prefix=Claud/ | tar x -C /tmp/w3',shell=True,check=True)
s=subprocess.Popen(['python3','-m','http.server','8126'],cwd='/tmp/w3',stdout=-3,stderr=-3);time.sleep(1)
U='http://localhost:8126/Claud/psych/'
try:
 with P() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);er=[]
  def pg(c=c):
    g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));return g
  g=pg();g.goto(U);g.wait_for_selector('#off.y')
  subprocess.run('cp ../*.* /tmp/w3/Claud/psych/',shell=True)
  g.reload();time.sleep(4);g.close();g=pg();g.goto(U);g.wait_for_selector('#off.y');assert g.locator('#tc').count();print('updated')
  s.kill();c.set_offline(True);g.close();g=pg();g.goto(U)
  T=lambda x:g.inner_text(x)
  W=lambda:g.evaluate('document.documentElement.scrollWidth<=innerWidth')
  g.screenshot(path='/tmp/h.png')
  for k in range(8):
    g.locator('[data-l]').nth(k).click();assert W();g.click('#h')
  # practice: answer, previous, skip, lesson, exit, resume
  g.click('#ts');q1=T('.qq');g.locator('.o').nth(1).click();a=g.locator('.o').all_inner_texts();assert g.locator('.o.g').count()==1 and T('#nx')=='Next'
  g.screenshot(path='/tmp/q.png');g.click('#ls');g.click('#p');assert T('.qq')==q1
  g.click('#nx');q2=T('.qq');g.click('#pv');assert T('.qq')==q1 and g.locator('.o').all_inner_texts()==a and g.locator('.o.g').count()==1
  g.click('#nx');assert T('.qq')==q2;assert T('#nx')=='Skip';g.click('#nx');q3=T('.qq');g.keyboard.press('b');assert g.locator('.o.g').count()==1
  g.click('#h');g.close();g=pg();g.goto(U);assert 'question 3' in T('#rs');g.click('#rs');assert T('.qq')==q3;g.click('#h')
  # all questions
  g.click('#al');n=0;figs=0
  while g.locator('.qq').count():
    figs+=g.locator('.f').count();g.locator('.o').first.click();assert g.locator('.o.g').count()==1;assert W();n+=1;g.click('#nx')
  print('all',n,'figs',figs,T('.big'));g.click('#h')
  m=T('#wr');g.click('#wr');g.locator('.o').first.click();g.click('#h')
  # mock: change answer, jump, finish
  g.click('#mk');g.locator('.o').nth(0).click();g.locator('.o').nth(2).click();assert g.locator('.o.pick').count()==1 and g.locator('.o.g').count()==0
  g.screenshot(path='/tmp/m.png');g.locator('[data-n="19"]').click();assert '19 empty' in T('#nx');g.locator('[data-n="1"]').click()
  g.click('#h');assert 'Mock' in T('#rs');g.click('#rs')
  for k in range(1,20):g.locator(f'[data-n="{k}"]').click();g.locator('.o').nth(0).click()
  assert T('#nx')=='Finish';g.click('#nx');print('mock',T('.big'),T('.m >> nth=1'));g.screenshot(path='/tmp/e.png');g.click('#h');assert 'Best' in T('#mk') and not g.locator('#rs').count()
  g.click('#tc');g.click('#nx');g.screenshot(path='/tmp/c.png');g.click('#nx');assert T('.top .m').startswith('2');g.click('#pv')
  tot=int(T('.top .m').split('/')[1])
  for k in range(tot):g.click('#nx');g.click('#nx')
  assert g.locator('#mk').count();print('cards',tot)
  c2=b.new_context(viewport={'width':1180,'height':820});c2.grant_permissions([]);
  g.click('#pr');assert W();g.screenshot(path='/tmp/p.png');g.click('#pc');tot=int(T('.top .m').split('/')[1])
  for k in range(tot):g.click('#nx');g.click('#nx')
  assert T('h1')=='Priority words';g.click('#pq');n=0
  while g.locator('.qq').count():g.locator('.o').first.click();g.click('#nx');n+=1
  g.click('#h');g.click('#pr');g.click('#pm');assert g.locator('.qq').count();g.click('#h');print('priority',tot,n)
  g.screenshot(path='/tmp/h.png');print('errors',er)
finally:s.kill()
