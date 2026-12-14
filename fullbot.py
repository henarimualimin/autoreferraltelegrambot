# ================================================================
# TELEGRAM AUTO REFERRAL + CREATE SESSION (FULL LOGGING)
# ================================================================
import os, sys, re, time, random, string, base64, json, traceback, subprocess
from time import sleep
from urllib.parse import urlparse
from datetime import datetime, timedelta, timezone

def _install_deps():
    deps = {
        "telethon": "telethon", "colorama": "colorama", "requests": "requests", 
        "faker": "faker", "emoji": "emoji", "bs4": "beautifulsoup4", 
        "func_timeout": "func_timeout", "anticaptchaofficial": "anticaptchaofficial"
    }
    for mod, pkg in deps.items():
        try: __import__(mod)
        except ImportError:
            print(f"[*] Installing {pkg}...")
            os.system(f"pip install {pkg} -q")
_install_deps()

from telethon import TelegramClient, sync, functions, types
from telethon.errors import *
from telethon.tl.functions.messages import *
from telethon.tl.functions.channels import JoinChannelRequest
from telethon.tl.functions.messages import ImportChatInviteRequest
from telethon.tl.types import InputMediaContact
from telethon.errors.rpcerrorlist import *
from requests import post as cpost
import requests
from colorama import Fore, Back, Style, init
from faker import Faker
from bs4 import BeautifulSoup
from func_timeout import FunctionTimedOut, func_timeout
from anticaptchaofficial.imagecaptcha import *
import emoji

init(autoreset=True)
fake = Faker()
r = requests.session()

API_ID_MAIN = 2182338
API_HASH_MAIN = 'fa411eff2ec7dcf61bdfadd2478e07bb'
API_ID_CREATE = 19237578
API_HASH_CREATE = '0d6ea918503661108b1a8ba8c9ba3c9d'

hijau = "\033[1;32m"; merah = "\033[1;31m"; kuning = "\033[1;33m"; biru = "\033[1;34m"
putih = "\033[1;37m"; ungu = "\033[1;35m"; cyan = "\033[1;36m"; emas = "\033[0;33m"
abu2 = "\033[0;37m"; res = "\033[1;0m"; bir = "\033[0;34m"; purple = "\033[1;35m"

plus = f"{putih}[{hijau}+{putih}]{res}"; tasi = f"{putih}[{merah}x{putih}]{res}"
tata = f"\r{putih}[{merah}?{putih}]{res}"; oke = f"\r{putih}[{hijau}✓{putih}]{res}"
pamerah = f"{putih}[{merah}!{putih}]{res}"; pahijau = f"{putih}[{hijau}✓{putih}]{res}"
pakuning = f"{putih}[{kuning}➢{putih}]{res}"; kur1 = f"{cyan}⟨{res}"; kur2 = f"{cyan}⟩{res}"
kur3 = f"{putih}[{biru}+{putih}]{res}"; grs = f"{bir}{'▬'*50}{res}"
kib = f"{biru}»{res}"; taku = f"{putih}[{kuning}-{putih}]{res}"

client = None; myself = None; usernamebot = ""
tmpmsg = False; ms_id = []; kto = 0; md = []
tmpjoin = ['@username']; donejoin = ['@username']
res_bot = 30; suc_msg = False; fail_msg = False; retry_msg = False
verifjoin = 'n'; apikey = ""; prov = ""; n_task = False; bps = False

banner = (f"""{kuning}

{merah} ██╗  ██╗██╗███╗   ██╗ ██████╗     ███████╗ ██████╗
{merah} ██║ ██╔╝██║████╗  ██║██╔════╝     ██╔════╝██╔════╝
{merah} █████╔╝ ██║██╔██╗ ██║██║  ███╗    ███████╗██║     
{putih} ██╔═██╗ ██║██║╚██╗██║██║   ██║    ╚════██║██║     
{putih} ██║  ██╗██║██║ ╚████║╚██████╔╝    ███████║╚██████╗
{putih} ╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝     ╚══════╝ ╚═════╝
{emas}╔════════════════════════╦════════════════════════╗
{emas}║{pakuning}{hijau}Script By{purple}: {kuning}@Yeniitaf{emas}║{pakuning}{cyan}GC{purple}: {putih}@airdropdiggerid{emas}║
{emas}╠════════════════════════╬════════════════════════╣
{emas}║{pakuning}{hijau}Script{purple}: {merah}Telegram Bot{emas}║{pakuning}{cyan}Version{purple}: {hijau}PREMIUM{merah}™   {emas}║
{emas}╚════════════════════════╩════════════════════════╝
{emas}╔═════════════════════════════════════════════════╗
{emas}║\t{kuning}Want to donate{merah}? {hijau} :{putih} 92013949 {cyan}BINANCE ID\t{emas}  ║
{emas}╚═════════════════════════════════════════════════╝""")

def cari(kata, sumber):
    if isinstance(kata, list):
        for kt in kata:
            if kt in str(sumber).lower(): return True
        return False
    return str(kata).lower() in str(sumber).lower()

def kalkulator(num1, num2, opr):
    if cari(['+', '➕'], opr): return int(num1) + int(num2)
    if cari(['-', '➖'], opr): return int(num1) - int(num2)
    if cari(['X', 'x', '✖️', '*'], opr): return int(num1) * int(num2)
    if cari(['/', '➗', ':'], opr): return int(num1) / int(num2)
    raise SystemError(f'Op {opr} not support!')

def getapikey():
    if not os.path.exists('apikey.txt'):
        print(f"{tasi} {merah}File apikey.txt tidak ditemukan!")
        return "", ""
    lkey = open("apikey.txt").read().splitlines()
    if not lkey: return "", ""
    ackey = random.choice(lkey).split('|')
    return ackey[0], ackey[1] if len(ackey) > 1 else "anticaptcha"

def faker_data():
    try:
        res = r.get("https://randomuser.me/api/?nat=us&format=json", timeout=5)
        if res.status_code == 200:
            return res.json()['results'][0]['name']
    except: pass
    return {
        'first': random.choice(['John','Jane','Mike','Emily','Robert','Linda']),
        'last': random.choice(['Smith','Johnson','Williams','Brown','Jones','Miller'])
    }

def azcaptcha(typ):
    print(f'{pakuning} {kuning}Call azcaptcha API...')
    while True:
        files = {'file': open('captcha.jpg', 'rb')}
        data = {'key': apikey, 'method': 'post', 'json': 1}
        a = r.post('http://azcaptcha.com/in.php', files=files, data=data, timeout=30).json()
        if a.get('status') == 1:
            while True:
                b = r.post("http://azcaptcha.com/res.php", data={"key": apikey, "action": "get", "id": a['request'], "json":1}, timeout=30).json()
                if b.get('status') == 1: return b['request']
                if b.get('status') == 0 and b['request'] != 'CAPCHA_NOT_READY': return None
                sleep(3)
        else: return None

def twocaptcha(typ):
    print(f'{pakuning} {kuning}Call 2captcha API...')
    while True:
        files = {'file': open('captcha.jpg', 'rb')}
        data = {'key': apikey, 'method': 'post', 'json': 1}
        a = r.post('http://2captcha.com/in.php', files=files, data=data, timeout=30).json()
        if a.get('status') == 1:
            while True:
                b = r.post("http://2captcha.com/res.php", data={"key": apikey, "action": "get", "id": a['request'], "json":1}, timeout=30).json()
                if b.get('status') == 1: return b['request']
                if b.get('status') == 0 and b['request'] != 'CAPCHA_NOT_READY': return None
                sleep(3)
        else: return None

def anticaptcha(typ):
    print(f'{pakuning} {kuning}Call anticaptcha API...')
    while True:
        img_str = base64.b64encode(open("captcha.jpg", 'rb').read()).decode('ascii')
        if typ == 'count':
            data = {'clientKey': apikey,'task': {'type': 'ImageToTextTask','body': img_str,'numeric': 1}}
        else:
            data = {'clientKey': apikey, 'task': {'type': 'ImageToTextTask', 'body': img_str}}
        ua = {'Accept': 'application/json','Content-Type': 'application/json'}
        a = r.post("https://api.anti-captcha.com/createTask", headers=ua, json=data, timeout=30).json()
        if a.get("errorId") == 0:
            while True:
                b = r.post("https://api.anti-captcha.com/getTaskResult", headers=ua, json={'clientKey': apikey,'taskId': a["taskId"]}, timeout=30).json()
                if b.get("status") == "ready": return b["solution"]["text"]
                sleep(3)
        else: return None

def rand_walet(respon):
    respon = str(respon).lower()
    if cari(['dgb','digibyte'], respon):
        return 'dgb1' + ''.join(random.choice(string.digits+string.ascii_lowercase) for i in range(40))
    elif cari(['trx','tron','trc20'], respon):
        return 'T' + ''.join(random.choice(string.digits+string.ascii_lowercase) for i in range(40))
    elif cari(['sol','solana'], respon):
        b58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
        return ''.join(random.choice(b58) for i in range(44))
    return ''.join(random.choice(string.ascii_letters+string.digits) for i in range(40))

def cek_cc(cct):
    global client, res_bot
    start_time = time.time()
    while True:
        if (int(time.time() - start_time) >= res_bot): return False
        try:
            for msg in client.get_messages(cct, limit=1):
                if msg.out == False: return msg
        except: pass
        sleep(2)

def cek_verif(channel_entity):
    global client, myself, res_bot
    start_time = time.time()
    while True:
        for msg in client.iter_messages(channel_entity, limit=1):
            if msg.out == False and (myself.first_name in msg.message or myself.username in msg.message):
                return msg
            if (int(time.time() - start_time) >= res_bot): return False
        sleep(2)

def verifybutton(channel_entity):
    global client
    rs=False
    rgp=cek_verif(channel_entity)
    if rgp and rgp.reply_markup:
        for wws in rgp.reply_markup.rows:
            for xix in wws.buttons:
                if cari(["prove you're human","click here to prove you're", "not a bot", "unmute"], xix.text):
                    if cari('url=', xix):
                        if cari('t.me/', xix.url) and cari('bot' , xix.url):
                            print(f'{pahijau} Klik verify URL: {putih}{xix.text}')
                            rs=True; urai = xix.url.split('?start='); break
                    else:
                        rgp.click(text=xix.text)
                        print(f'{pahijau} Klik verify: {putih}{xix.text}')
                        sleep(5)
        if rs:
            bts=urai[0].split('t.me/')[1]; par=urai[1]
            client(StartBotRequest(bts,peer=bts,start_param=par))
            sleep(5)
            for mss in client.iter_messages(bts, limit=5, reverse=False):
                if cari(['please complete the above', 'captcha'] , mss.message):
                    client.download_media(mss, "captcha.jpg")
                    if prov == 'anticaptcha':kode = anticaptcha('image')
                    if prov == '2captcha':kode = twocaptcha('image') 
                    if prov == 'azcaptcha':kode = azcaptcha('image')
                    clk=0; kli=False
                    if mss.reply_markup:
                        for tmt in mss.reply_markup.rows:
                            for ttmt in tmt.buttons:
                                if kode == ttmt.text:
                                    mss.click(clk)
                                    print(f'{pahijau} Verifikasi captcha join: {putih}{ttmt.text}')
                                    kli=True; break
                                if kli:break
                                clk+=1

def joined(nm, bb):
    global client, kto
    stjoin = False; vertu=False
    if cari('t.me/', nm) :
        chl = nm.split('t.me')[1]
        if cari('/joinchat/', chl) or cari('/+', chl):
            if cari('/joinchat/', chl): nm = chl.replace('/joinchat/','')
            if cari('/+', chl): nm = chl.replace('/+','')
            stjoin = True
            if not nm in tmpjoin:
                tmpjoin.append(nm)
                try:
                    ceklink = client(CheckChatInviteRequest(nm))
                    nm_group = getattr(ceklink.chat, 'title', getattr(ceklink, 'title', 'Unknown'))
                    client(ImportChatInviteRequest(nm))
                    channel_entity=client.get_entity('https://t.me/joinchat/'+nm)
                    if verifjoin=='y':
                        try:verifybutton(channel_entity);vertu=True
                        except:pass
                    kto+=1
                    print(f"{pahijau} Join private: {putih}{nm_group}")
                    sleep(3)
                except Exception as err:
                    if cari('too many channels/supergroups', err): 
                        print(f"{tasi} {kuning}Terlalu banyak join channel/grup")
        else:
            if cari('/', chl): nm = chl.replace('/', '')
            else: nm = chl
            
    if stjoin != True:
        if not nm in tmpjoin:
            tmpjoin.append(nm)
            try: channel_entity = client.get_entity(nm)
            except: channel_entity=False
            if channel_entity != False :
                try:
                    if cari('channel(id=', channel_entity):
                        if channel_entity.left==False:
                            print(f"{pahijau} Sudah join: {putih}{channel_entity.title}")
                        else:
                            client(JoinChannelRequest(channel_entity))
                            if verifjoin=='y':
                                try:verifybutton(channel_entity)
                                except:pass
                            kto+=1
                            print(f"{pahijau} Join public: {putih}{channel_entity.title}")
                            sleep(3)
                except Exception: pass

def scan_channel(pesan, bb):
    global client
    try: c_entities = len(pesan.entities)
    except: c_entities = 0
    if c_entities != 0:
        for ii in pesan.entities:
            if cari('url=', ii) and cari(['https://t.me/', 'http://t.me/'], ii.url):
                url = ii.url.replace("/+",'/joinchat/') if 't.me/+' in ii.url else ii.url
                if not cari(['/joinchat/'], url): url = url.split('t.me/')[1]
                if str(url) not in tmpjoin: joined(url, bb)
    getlistjoinat = re.findall(r'(@[\w]+[\w$])', str(pesan.message))
    if getlistjoinat:
        for nm in getlistjoinat:
            if not cari('@channel', nm) and str(nm.replace("@",'')) not in tmpjoin: joined(nm.replace("@",''), bb)
    if pesan.reply_markup:
        for tm in pesan.reply_markup.rows:
            for ttm in tm.buttons:
                if cari('url=', ttm) and cari(['https://t.me/', 'http://t.me/'], ttm.url):
                    url = ttm.url.replace("/+",'/joinchat/') if 't.me/+' in ttm.url else ttm.url
                    if not cari(['/joinchat/'], url): url = url.split('t.me/')[1]
                    if str(url) not in tmpjoin: joined(url, bb)

def ms_dt(msg):
    if (msg.date > datetime.now(timezone.utc) - timedelta(seconds=res_bot)): return True
    return False

def cek_msg():
    global client, usernamebot, tmpmsg, ms_id, res_bot, md
    w=0; start_time = time.time()
    while True:
        if (int(time.time() - start_time) >= res_bot): return False
        sleep(3)
        try:
            for msg in client.get_messages(usernamebot, limit=1):
                if msg.out == False:
                    if ms_dt(msg) and str(msg.date) not in md:
                        is_media = msg.media is not None
                        is_text_valid = msg.message and not cari(['this bot was created','i did not understand','error happened','bug report','sponsored', 'advertising'], msg.message)
                        
                        if is_media or is_text_valid:
                            if str(msg.id) not in ms_id:
                                md.append(str(msg.date)); return msg
                        elif msg.message and not is_text_valid:
                            try: client.delete_messages(usernamebot,msg.id)
                            except: pass
        except: pass

def same_msg(tmp):
    global client, usernamebot, res_bot
    start_time = time.time(); w=0
    while True:
        resp = client.get_messages(usernamebot, limit=2)
        msg=resp[0] if resp else None
        if msg and msg.from_id == None:
            if msg.message != tmp: return msg
            if w > 9: return msg
            w+=1
        if (int(time.time() - start_time) >= res_bot): return msg
        sleep(2)

# ================================================================
# ENGINE UTAMA: DEF HAJAR (FULL LOGGING)
# ================================================================
def hajar(bb, url_target):
  global client, myself, usernamebot, tmpmsg, ms_id, kto, md, n_task, bps
  urai = urlparse(url_target)
  usernamebot = urai.path.replace('/','')
  try:client(UnblockRequest(usernamebot))
  except:pass
  print(f'{kur3}{kuning} Target Bot {merah} :{putih}', url_target)
  
  if urai.query != '': idm = client(StartBotRequest(bot=usernamebot,peer=usernamebot,start_param=urai.query.replace('start=',''))).updates[1].message.id
  else: idm=client.send_message(usernamebot, message='/start').id
  
  bot_entity = client.get_entity(usernamebot)
  print(f'{pahijau} Bot: {putih}{bot_entity.first_name}\n{grs}')
  
  fake_data = faker_data()
  P_hone=f'+ {myself.phone}'
  F_irstName=myself.first_name; L_astName=myself.last_name
  fname = fake_data.get('first', 'John'); lname = fake_data.get('last', 'Doe')
  acak = random.randint(1,999)
  
  print(f"{pakuning} Mengirim /start...")
  
  n_task=False; tbs=False; ckp=0; readmsg=0; g_cp=0; w=0
  ms_id=[]; sub1=[]; md=[]
  sleep(5)
  
  while True:
      try:
        if bps: bps=False
        else: sleep(5); respon_msg = cek_msg()
        
        if respon_msg == False: raise SystemError(f'{merah} Bot not response: {res_bot} seconds')
        
        ckp+=1
        print(f"\r{' '*60}", end='\r')
        c_tot = len([cb for cb in str(respon_msg.message).splitlines() if len(cb) != 0])
        
        if cari('maintenance', respon_msg.message): raise SystemError('Bot maintenance!')
        
        # ==========================================
        # PRIORITAS 1: CAPTCHA GAMBAR
        # ==========================================
        if respon_msg.media:
            print(f'{pahijau} Captcha GAMBAR terdeteksi, memproses API...')
            for message in client.iter_messages(usernamebot, limit=1): 
                client.download_media(message, "captcha.jpg")
            img_str = base64.b64encode(open("captcha.jpg", 'rb').read()).decode('ascii')
            typ = 'count' if 'number of diamonds' in str(respon_msg.message) else 'image'
            
            huda=False
            if os.path.exists('data_captcha.txt'):
                for igm in open('data_captcha.txt').read().splitlines():
                    if igm.split()[0] == str(img_str): 
                        kode=igm.split()[1]; huda=True; 
                        print(f'{pahijau} Captcha dari CACHE: {putih}{kode}')
                        break
            
            if not huda:
                if prov == 'anticaptcha': kode = anticaptcha(typ)
                elif prov == '2captcha': kode = twocaptcha(typ) 
                elif prov == 'azcaptcha': kode = azcaptcha(typ)
                if kode: 
                    open('data_captcha.txt', 'a+').write(f'{img_str} {kode}\n')
                    print(f'{pahijau} Captcha Solved API: {putih}{kode}')
                else: raise SystemError('Gagal API Captcha')

            client.send_message(usernamebot, kode)
            print(f'{pahijau} Kirim Captcha: {putih}{kode}')
            sleep(5)
            respon_msg = cek_msg(); bps=True
            if cari(['enter the captcha', 'solve'], respon_msg.message) and respon_msg.media:
                g_cp += 1
                if g_cp >= 2: raise SystemError('Failed bypass captcha!')
                print(f"{tasi} Captcha salah, coba lagi ({g_cp}/2)...")
                continue 
            continue

        # ==========================================
        # PRIORITAS 2: CEK SUKSES/GAGAL
        # ==========================================
        if respon_msg.reply_markup and ckp < 2:
            for tm in respon_msg.reply_markup.rows:
                for ttm in tm.buttons:
                    if cari(['stat','claim','leaderboard', 'bonus', 'withdraw', 'balance'], ttm.text) and not cari(['join','flokidao 📥','⚙️ account details'], respon_msg.reply_markup): 
                        raise SystemError('Already This Bot, Task not complete!') 
        
        if cari(['congratulations', 'congrats','bot?start='], respon_msg.message) or tbs:
            print(f'{pahijau}{hijau} SUKSES: {respon_msg.message[:150]}')
            break
        if fail_msg != False and cari(fail_msg, respon_msg.message): 
            raise SystemError('Task failed!')
        if retry_msg != False and cari(retry_msg, respon_msg.message):
            print(f"{pahijau} Bot minta retry, kirim /start...")
            client.send_message(usernamebot, '/start'); n_task=True; sleep(5); continue
        
        # ==========================================
        # PRIORITAS 3: CAPTCHA TEKS / MATH
        # ==========================================
        if cari('please solve the task to start: enter number', respon_msg.message):
            num = re.findall('([\d.]*\d+)', respon_msg.message)[0]
            print(f'{pahijau} Captcha Angka: {putih}{num}')
            client.send_message(usernamebot, num); sleep(5); continue

        elif cari('please select the image above', respon_msg.message):
            print(f'{pahijau} Captcha PILIH GAMBAR (emoji)...'); cp = 0
            while True:
                st_click = False
                for idx_btn, tm in enumerate(respon_msg.reply_markup.rows):
                    for ttm in tm.buttons:
                        if cari(["🎮", "📷", "📱", "⌚️", "💻", "🚗", "📻", "📦"], ttm.text):
                            respon_msg.click(idx_btn); st_click = True
                            print(f'{pahijau} Klik emoji: {putih}{ttm.text}')
                if st_click:
                    sleep(5)
                    respon_msg = cek_msg(); bps=True
                    if cari('please select the image above', respon_msg.message): cp += 1
                    else: break
                else: raise SystemError('Failed to bypass captcha!')

        elif cari('please tap', respon_msg.message):
            s_num = re.findall('([\d.]*\d+)', respon_msg.message)[0]
            print(f'{pahijau} Captcha Tap Angka: {putih}{s_num}')
            for idx_btn, tm in enumerate(respon_msg.reply_markup.rows):
                for ttm in tm.buttons:
                    if cari(s_num, ttm.text): 
                        respon_msg.click(idx_btn)
                        print(f'{pahijau} Klik: {putih}{ttm.text}')
            sleep(5); continue

        elif cari([' = ?','solve it','math'], respon_msg.message) and len(re.findall('([\d.]*\d+)', respon_msg.message)) >= 2 and c_tot <=5:
            scan_num = re.findall('([\d.]*\d+)', respon_msg.message)
            if len(scan_num) == 2:
                a1, a2 = scan_num[0], scan_num[1]
                top = str(respon_msg.message).split(a1)[1].split(a2)[0].replace(' ', '')
                res = kalkulator(a1, a2, top)
                print(f'{pahijau} Captcha Math: {putih}{a1} {top} {a2} = {res}')
                client.send_message(usernamebot, str(res))
            sleep(5); continue

        # ==========================================
        # PRIORITAS 4: AUTO JOIN CHANNEL
        # ==========================================
        scan_channel(respon_msg, bb)
        
        # ==========================================
        # PRIORITAS 5: AUTO KLIK TOMBOL & LINK
        # ==========================================
        if respon_msg.reply_markup:
            cckl=False
            for idx_btn, tm in enumerate(respon_msg.reply_markup.rows):
                for ttm in tm.buttons:
                    # Simulasi klik link YouTube/Twitter
                    if cari(["youtube","twitter","subscribe"], ttm.text) and cari('url=', ttm):
                        if str(ttm.url) not in sub1:
                            try: 
                                r.post(ttm.url, headers={'User-Agent':'Mozilla/5.0'}, timeout=10)
                                print(f'{pahijau} Klik link: {putih}{ttm.text} {biru}({ttm.url[:50]}...)')
                                sub1.append(str(ttm.url))
                            except: pass
                    
                    # Klik tombol Next/Claim/Verify/Submit
                    if cari(['✅','next','join airdrop','joined','submit','confirm','done','accept','check','continue','join','verify','skip'], ttm.text) and not cari('url=', ttm):
                        respon_msg.click(idx_btn)
                        print(f'{pahijau} Klik tombol: {putih}{ttm.text}')
                        cckl=True; break
                if cckl: break
            if cckl: 
                sleep(5)
                continue

        # ==========================================
        # PRIORITAS 6: SUBMIT DATA (SOSMED/WALLET)
        # ==========================================
        sdt=False
        if cari(['please submit','please paste','please write','please type','please enter','please send', 'please input','Please enter your X'], respon_msg.message): sdt=True
        elif cari(['address','submit', 'enter', 'send', 'input','write','paste','solana', 'wallet', 'bep20', 'erc20'], respon_msg.message) and cari(['you','wallet','address'],respon_msg.message):
            if c_tot <= 9 or not cari('task', respon_msg.message): sdt = True
            
        if sdt:
            # === TWITTER / X ===
            if cari(['retweet','twitter'], respon_msg.message):
                try: twitter = open("twitter.txt").read().splitlines()[bb]
                except: twitter = f'{fname}{lname}{acak}'
                if 'https://' in twitter: twitter = twitter.replace('https://twitter.com/', '').replace('https://x.com/', '')
                if len(twitter) > 15: twitter = str(f'{twitter[:10]}{acak}').lower()
                if cari(['username', 'profile'], respon_msg.message):
                    twitter = f"https://x.com/{twitter}" if cari('link', respon_msg.message) else f"@{twitter}"
                elif cari('retweet', respon_msg.message):
                    twitter = f'https://x.com/{twitter}/status/146377{acak}681{acak}686086'
                else:
                    twitter = f"https://twitter.com/{twitter}" if cari('link', respon_msg.message) else f"@{twitter}"
                
                print(f'{pahijau} Submit Twitter/X: {putih}{twitter}')
                client.send_message(usernamebot, twitter); n_task=True; sleep(5); continue
            
            # === WALLET (STRICT) ===
            elif cari(['wallet','address','solana address','trx','tron','erc20','erc-20','bep20','bep-20','bsc','evm','polygon','matic','metamask','binance','trust wallet','ethereum','eth','usdt'], respon_msg.message):
                n_wal=True; n_task=True
                
                if cari(['sol','solana'], respon_msg.message): 
                    w_type = "sol.txt"; chain_name = "Solana"
                elif cari(['trx','trc','tron'], respon_msg.message): 
                    w_type = "trx.txt"; chain_name = "TRON"
                elif cari(['ton','toncoin'], respon_msg.message): 
                    w_type = "ton.txt"; chain_name = "TON"
                elif cari(['dgb','digibyte'], respon_msg.message): 
                    w_type = "dgb.txt"; chain_name = "DigiByte"
                elif cari(['evm','eth','bsc','bep20','bep-20','binance','trust wallet','metamask','polygon','matic','erc20','erc-20','smart chain','usdt','ethereum'], respon_msg.message): 
                    w_type = "bsc.txt"; chain_name = "BSC/EVM"
                else: 
                    w_type = "wallet.txt"; chain_name = "Generic"
                
                print(f'{pakuning} Bot minta wallet {putih}{chain_name}{pakuning}, mengambil dari {putih}{w_type}...')
                
                try:
                    if not os.path.exists(w_type):
                        raise FileNotFoundError(f"File {w_type} tidak ditemukan")
                    
                    wallets = [w.strip() for w in open(w_type).read().splitlines() if w.strip()]
                    if not wallets:
                        raise ValueError(f"File {w_type} kosong")
                    
                    wallet = wallets[bb % len(wallets)]
                    
                    if w_type == "bsc.txt" and not wallet.startswith("0x"):
                        raise ValueError(f"Wallet di {w_type} harus diawali '0x'. Yang terbaca: {wallet[:10]}...")
                    
                    if w_type == "bsc.txt" and len(wallet) != 42:
                        print(f"{tasi}{kuning} Peringatan: Wallet BSC panjang {len(wallet)}, biasanya 42 karakter")
                        
                except (FileNotFoundError, ValueError) as e:
                    if w_type == "bsc.txt":
                        print(f"{pamerah} {merah}ERROR: {str(e)}")
                        print(f"{pamerah} {merah}Bot minta wallet {chain_name}, tapi bsc.txt tidak valid!")
                        print(f"{tasi} {kuning}Cara fix: Buat file bsc.txt isinya alamat wallet 0x... (1 per baris)")
                        print(f"{tasi} {kuning}Skip akun ini...")
                        raise SystemError(f"bsc.txt tidak valid untuk wallet BSC")
                    else:
                        print(f"{tasi}{kuning} File {w_type} tidak ditemukan. Generate wallet random {chain_name}...")
                        wallet = rand_walet(respon_msg.message)
                
                print(f'{pahijau} Submit Wallet {chain_name} ({w_type}): {putih}{wallet}')
                client.send_message(usernamebot, wallet)
                sleep(5); continue
            
            # === EMAIL ===
            elif cari(['email','e-mail','gmail','mail'], respon_msg.message):
                mail = f"{fname}{lname}{acak}@gmail.com"
                print(f'{pahijau} Submit Email: {putih}{mail}')
                client.send_message(usernamebot, mail); n_task=True; sleep(5); continue
            
            # === TELEGRAM USERNAME ===
            elif cari(['telegram username','tg username','your telegram'], respon_msg.message):
                me = client.get_me()
                tele = f"@{me.username}" if me.username else f"@{fname}{acak}"
                print(f'{pahijau} Submit Telegram Username: {putih}{tele}')
                client.send_message(usernamebot, tele); n_task=True; sleep(5); continue
            
            # === DISCORD ===
            elif cari(['discord'], respon_msg.message):
                discord = f"{fname}{lname}{acak}"
                if cari('@', respon_msg.message): discord = f"@{discord}"
                print(f'{pahijau} Submit Discord: {putih}{discord}')
                client.send_message(usernamebot, discord); n_task=True; sleep(5); continue
            
            # === REDDIT ===
            elif cari(['reddit'], respon_msg.message):
                reddit = f"{fname}_{lname}{acak}"
                if cari('reddit.com', respon_msg.message): reddit = f'https://reddit.com/u/{reddit}'
                print(f'{pahijau} Submit Reddit: {putih}{reddit}')
                client.send_message(usernamebot, reddit); n_task=True; sleep(5); continue
            
            # === INSTAGRAM ===
            elif cari(['instagram'], respon_msg.message):
                ig = f"{fname}.{lname}{acak}"
                if cari('instagram.com', respon_msg.message) or cari('link', respon_msg.message): ig = f'https://instagram.com/{ig}'
                print(f'{pahijau} Submit Instagram: {putih}{ig}')
                client.send_message(usernamebot, ig); n_task=True; sleep(5); continue
            
            # === FACEBOOK ===
            elif cari(['facebook'], respon_msg.message):
                fb = f"{fname}.{lname}{acak}"
                if cari('facebook.com', respon_msg.message) or cari('link', respon_msg.message): fb = f'https://facebook.com/{fb}'
                print(f'{pahijau} Submit Facebook: {putih}{fb}')
                client.send_message(usernamebot, fb); n_task=True; sleep(5); continue
            
            # === MEDIUM ===
            elif cari(['medium'], respon_msg.message):
                medium = f"@{fname}{lname}{acak}"
                if cari('medium.com', respon_msg.message) or cari('link', respon_msg.message): medium = f'https://medium.com/{medium}'
                print(f'{pahijau} Submit Medium: {putih}{medium}')
                client.send_message(usernamebot, medium); n_task=True; sleep(5); continue
            
            # === TIKTOK ===
            elif cari(['tiktok'], respon_msg.message):
                tt = f"{fname}{acak}"
                if cari('tiktok.com', respon_msg.message) or cari('link', respon_msg.message): tt = f'https://tiktok.com/@{tt}'
                print(f'{pahijau} Submit TikTok: {putih}{tt}')
                client.send_message(usernamebot, tt); n_task=True; sleep(5); continue
            
            # === YOUTUBE ===
            elif cari(['youtube'], respon_msg.message):
                yt = f"https://youtube.com/c/{fname}{lname}{acak}"
                print(f'{pahijau} Submit YouTube: {putih}{yt}')
                client.send_message(usernamebot, yt); n_task=True; sleep(5); continue
            
            # === LINKEDIN ===
            elif cari(['linkedin'], respon_msg.message):
                li = f"{fname}-{lname}-{acak}{acak}"
                if cari('linkedin.com', respon_msg.message): li = f'https://linkedin.com/in/{li}'
                print(f'{pahijau} Submit LinkedIn: {putih}{li}')
                client.send_message(usernamebot, li); n_task=True; sleep(5); continue
            
            # === SNAPSHOT ===
            elif cari(['snapshot'], respon_msg.message):
                snap = f"{fname}.{lname}{acak}"
                if cari('snapshot.org', respon_msg.message) or cari('link', respon_msg.message): snap = f'https://snapshot.org/#/{snap}'
                print(f'{pahijau} Submit Snapshot: {putih}{snap}')
                client.send_message(usernamebot, snap); n_task=True; sleep(5); continue
            
            # === Z-NETWORK ===
            elif cari(['z network','znetwork'], respon_msg.message):
                zn = f"{fname}{lname}{acak}"
                print(f'{pahijau} Submit Z-Network: {putih}{zn}')
                client.send_message(usernamebot, zn); n_task=True; sleep(5); continue

      except KeyboardInterrupt:
          sleep(1.7); raise SystemError('Skip Taks Account!')
      except SystemError:
          raise
      except Exception as e:
          print(f"{pamerah} Error: {str(e)}"); break

# ================================================================
# MENU 1: CREATE SESSION
# ================================================================
def create_session():
    if not os.path.exists("session"): os.makedirs("session")
    phone = input(f"{plus}{hijau} Input no Telegram (contoh: +628...): ").strip()
    if not phone: return
    
    client_create = TelegramClient(f"session/{phone}", API_ID_CREATE, API_HASH_CREATE)
    try:
        client_create.connect()
        if not client_create.is_user_authorized():
            client_create.send_code_request(phone)
            code = input(f"{tata}{cyan} Input code OTP: ").strip()
            try:
                client_create.sign_in(phone, code)
            except SessionPasswordNeededError:
                pw = input(f"{tata}{cyan} Input Password 2FA: ").strip()
                client_create.sign_in(password=pw)
            print(f"{oke}{hijau} Sukses Create {phone}")
            with open("list.txt", "a") as f: f.write(f"{phone}\n")
        else:
            print(f"{oke}{merah} Sesi {phone} sudah ada.")
    except Exception as e:
        print(f"{tasi}{merah} Error: {str(e)[:80]}")
    finally:
        try: client_create.disconnect()
        except: pass

# ================================================================
# MENU 2: AUTO REFERRAL
# ================================================================
def auto_referral():
    global client, myself, res_bot, suc_msg, fail_msg, retry_msg, verifjoin, md, tmpjoin, donejoin, apikey, prov
    
    print(f"\n{pakuning} {cyan}Persiapan Auto Referral...\n")
    bot_link = input(f"{plus}{hijau} Link Bot: ").strip()
    if "?start=" not in bot_link:
        print(f"{tasi}{merah} Link harus ada ?start=!"); return
        
    if not os.path.exists("session"):
        print(f"{tasi}{merah} Folder session tidak ada!"); return
        
    ar = [f for f in os.listdir("session") if f.endswith('.session') and not f.endswith('-journal')]
    if not ar:
        print(f"{tasi}{merah} Tidak ada session!"); return
    ttl_acc = len(ar)
    print(f"{hijau}[✓] Ditemukan {ttl_acc} session\n")

    print(f"{kuning}─── Range Session ───")
    try:
        s = input(f"{plus}{hijau} Start index (1-{ttl_acc}, kosong=1): ").strip()
        start_idx = int(s) if s else 1
        e = input(f"{plus}{hijau} End index (1-{ttl_acc}, kosong={ttl_acc}): ").strip()
        end_idx = int(e) if e else ttl_acc
        if start_idx < 1 or end_idx > ttl_acc or start_idx > end_idx:
            print(f"{tasi}{merah} Range invalid!"); return
    except: return

    try:
        d = input(f"{plus}{hijau} Delay antar akun (detik, default 15): ").strip()
        delay = int(d) if d else 15
    except: delay = 15
    
    try: res_bot = int(input(f'{plus}{hijau} Jeda bot tidak merespon (default 30 detik): ').strip() or 30)
    except: res_bot = 30

    verifjoin = input(f"{plus}{hijau} Verifikasi Join Grup? [y/n]: ").strip().lower()
    lafv = 'y' if verifjoin != 'y' else 'n'

    apikey, prov = getapikey()
    if not apikey: print(f"{tasi}{merah} Peringatan: apikey.txt kosong!")

    sukses, gagal = 0, 0
    count = 0

    for idx, filename in enumerate(sorted(ar), start=1):
        if idx < start_idx or idx > end_idx: continue
        count += 1
        nomor = filename.split('.')[0]
        
        print(f"\n{biru}{'='*50}")
        print(f"{kuning}[{cyan}{count}/{end_idx - start_idx + 1}{kuning}] {putih}(Session #{idx}) Akun: {hijau}{nomor}")
        print(f"{biru}{'='*50}")

        if os.path.exists(f"session/{nomor}.session-journal"):
            print(f"{tasi}{kuning} Session is online, skipping...")
            continue

        try:
            client = TelegramClient(f"session/{nomor}", API_ID_MAIN, API_HASH_MAIN)
            client.connect()
            
            if not client.is_user_authorized():
                print(f"{tasi}{merah} Session error")
                client.disconnect(); continue
                
            myself = client.get_me()
            print(f"{hijau}[✓] Login: {myself.first_name}")
            
            md = []; tmpjoin = ['@username']; donejoin = ['@username']
            
            hajar(count, bot_link)
            sukses += 1
            
            if lafv == 'y':
                for nm in tmpjoin:
                    try:
                        ent = client.get_entity(nm) if not cari('joinchat', nm) else client.get_entity('https://t.me/joinchat/'+nm)
                        client(LeaveChannelRequest(ent))
                        print(f"{pahijau} Leave: {putih}{ent.title}")
                        sleep(2)
                    except: pass
                    
        except FloodWaitError as e:
            print(f"{tasi}{kuning} FloodWait {e.seconds}s")
            sleep(e.seconds + 5); gagal += 1
        except SystemError as e:
            print(f"{tasi}{kuning} Skip: {str(e)[:80]}")
            gagal += 1
        except Exception as e:
            print(f"{tasi}{merah} Error akun: {str(e)[:100]}")
            gagal += 1
        finally:
            try: client.disconnect()
            except: pass

        if count < (end_idx - start_idx + 1):
            print(f"{cyan}⏱️  Delay {delay}s...")
            for j in range(delay, 0, -1):
                print(f"{kuning}Tunggu {j}s...{res}", end="\r")
                sleep(1)
            print(" "*30, end="\r")

    print(f"\n{hijau}{'='*50}")
    print(f"{hijau}[✓] SELESAI! Sukses: {sukses} | Gagal: {gagal}")
    print(f"{hijau}{'='*50}\n")

# ================================================================
# MENU UTAMA
# ================================================================
def main_menu():
    while True:
        os.system("clear" if os.name == "posix" else "cls")
        print(banner)
        print(f"\n{putih}[{hijau}+{putih}] {kuning}Menu Tools")
        print(f"{putih}[{hijau}+{putih}] {putih}1. Create Session Telegram")
        print(f"{putih}[{hijau}+{putih}] {putih}2. Auto Referral Telegram (Hajar Engine)")
        print(f"{putih}[{hijau}+{putih}] {putih}0. Exit")
        try:
            choice = input(f"\n{plus}{hijau} Pilih Menu: ").strip()
            if choice == '1':
                create_session()
            elif choice == '2':
                auto_referral()
                input(f"\n{plus}{hijau} Tekan Enter untuk kembali...")
            elif choice == '0':
                sys.exit()
        except KeyboardInterrupt:
            sys.exit()

if __name__ == "__main__":
    main_menu()
