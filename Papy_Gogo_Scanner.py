import sys, os
import platform
import subprocess
import pip
from playsound import playsound

try:
    import requests,random
    from colorama import Fore
except:
    os.system('pip install requests')
    os.system('pip install urllib3')
    os.system('pip install colorama')
    os.system('pip install time')

import requests, random, urllib3, time
from colorama import Fore
from urllib3.exceptions import InsecureRequestWarning
urllib3.disable_warnings(InsecureRequestWarning)

# --- BEGIN: Robust session.get retry monkeypatch (v4: returns Response on final failure) ---
import requests
import time
from urllib3.exceptions import ProtocolError
from requests.exceptions import ConnectionError, ChunkedEncodingError, ReadTimeout, SSLError

_orig_session_get = requests.Session.get

def _robust_get(self, url, *args, **kwargs):
    """Robust GET with retries against closed connections.
    On final failure, returns an empty requests.Response with status_code 0 instead of raising,
    so calling code can continue and handle missing responses safely.
    """
    retries = kwargs.pop('_retries', 4)
    backoff = kwargs.pop('_backoff', 1)
    for attempt in range(1, retries + 1):
        try:
            return _orig_session_get(self, url, *args, **kwargs)
        except (ConnectionError, ProtocolError, ChunkedEncodingError, ReadTimeout, SSLError) as exc:
            # If it's the last attempt, return an empty Response instead of raising
            if attempt == retries:
                try:
                    resp = requests.models.Response()
                    resp.status_code = 0
                    resp._content = b''
                    resp.url = url
                    return resp
                except Exception:
                    # Fallback: raise if we can't construct a Response
                    raise
            # wait then retry
            try:
                time.sleep(backoff * attempt)
            except Exception:
                pass
            try:
                self.close()
            except Exception:
                pass
            try:
                self.mount("http://", requests.adapters.HTTPAdapter())
                self.mount("https://", requests.adapters.HTTPAdapter())
            except Exception:
                pass
    # fallback once more (shouldn't happen)
    try:
        return _orig_session_get(self, url, *args, **kwargs)
    except Exception:
        resp = requests.models.Response()
        resp.status_code = 0
        resp._content = b''
        resp.url = url
        return resp

requests.Session.get = _robust_get
# --- END: Robust session.get retry monkeypatch ---



urllib3.util.ssl_.DEFAULT_CIPHERS = (
    "TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM-SHA384:ECDHE:!COMP"
)
nickn=""
white=("""\033[38;5;94m\n""") 
if nickn=="":
	nickn=input("""\33[0m\33[34m \n
╔═════════════════════                
║PY:Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3
║Enter your username:      
║If nothing is written, then "PAPY GOGO"
║will be automatically written to HiTS.FiLE
║Press ENTER or write your Nick:= """)                 

if nickn=="":
	nickn="Papy Gogo"
os.system("cls" if os.name == "nt" else "clear")

# Get the script name
script_name = os.path.basename(__file__)

feyzo=(f"""\33[0m\33[32m    
╔═════════════════════                
║  Android Scanner w/Portal Checker
║  PY  :  Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3
║  Build  : {script_name}        
║  Sound-On, Exp+Delay Option    
╚═════════════════════                 
\33[0m\33[0;1;5;m""")

os.system("cls" if os.name == "nt" else "clear")
print(feyzo)
print("""\033[0;94m Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3 \n\033[1;32m """)

Host=input("Url&Port: ")
if 'http://' in Host:
    Host = Host.split("://")[1]
    Host = Host.split('/')[0]
Host = Host.replace('/c/', '')
Host = Host.replace('/c', '')
Host = Host.replace('/', '')

# ============ AJOUT: GEO METHOD SELECTION ============
print("""\33[0m\33[33m
GEO METHOD ENABLED OR DISABLED!

0 or Enter = GEO Disabled
1 = GEO Mini -(Best for all GEO Serv)
2 = GEO Cloud -(Works on 95% GEO Serv)
3 = GEO Vless -(Works on 85% GEO Serv)
4 = GEO Full -(Works on specific Serv)
Attention: GEO Full may not work on all.
""")

geo_choice = input("ANSWER = ").strip()
if geo_choice == "":
    geo_choice = "0"
# ============ FIN AJOUT ============

def apply_geo_method(choice):
    """
    Applique la méthode GEO choisie en modifiant les headers, proxies, etc.
    Retourne un dict de paramètres à utiliser dans les requêtes.
    """
    geo_params = {
        "headers": {},
        "proxies": None,
        "verify": True,
        "timeout": 10
    }
    
    if choice == "0":
        # GEO Disabled - Rien à changer
        geo_params["description"] = "GEO Disabled"
    elif choice == "1":
        # GEO Mini - Ajout d'un header de localisation générique
        geo_params["headers"]["X-Forwarded-For"] = "8.8.8.8"
        geo_params["headers"]["CF-IPCountry"] = "US"
        geo_params["headers"]["Accept-Language"] = "en-US,en;q=0.9"
        geo_params["description"] = "GEO Mini - Best for all GEO Serv"
    elif choice == "2":
        # GEO Cloud - Utilisation d'un header Cloudflare
        geo_params["headers"]["CF-Connecting-IP"] = "1.1.1.1"
        geo_params["headers"]["X-Real-IP"] = "104.16.132.229"
        geo_params["headers"]["X-Forwarded-Proto"] = "https"
        geo_params["description"] = "GEO Cloud - Works on 95% GEO Serv"
    elif choice == "3":
        # GEO Vless - Headers avancés pour contourner GEO
        geo_params["headers"]["X-Real-IP"] = "185.220.101.1"
        geo_params["headers"]["Accept-Language"] = "en-US,en;q=0.9"
        geo_params["headers"]["X-Client-IP"] = "185.220.101.1"
        geo_params["description"] = "GEO Vless - Works on 85% GEO Serv"
    elif choice == "4":
        # GEO Full - Méthode agressive
        geo_params["headers"]["X-Client-IP"] = "212.102.33.1"
        geo_params["headers"]["X-Forwarded-Host"] = "google.com"
        geo_params["headers"]["X-Originating-IP"] = "212.102.33.1"
        geo_params["headers"]["X-Remote-IP"] = "212.102.33.1"
        geo_params["headers"]["X-Remote-Addr"] = "212.102.33.1"
        geo_params["verify"] = False  # Désactive la vérification SSL
        geo_params["description"] = "GEO Full - Works on specific Serv"
    
    return geo_params

# Appliquer la méthode GEO choisie
geo_params = apply_geo_method(geo_choice)
print(f"\n\33[92m[+] GEO Method Activated: {geo_params['description']}\33[0m\n")

def search_panel(url, geo_params):
    best_result = {"status": "", "url": ""}

    def print_status(status_code, admin):
        status = "\33[92m"
        fx = ""
        if status_code == 200:
            status = "\33[92m [ 200 ]\33[0m"
            fx = "\33[1;32m"
        if status_code == 401:
            status = "\33[95m [ 401 ]\33[0m"
            fx = "\33[1;32m"
        if status_code == 403:
            status = "\33[91m [ 403 ]\33[0m"
            fx = "\33[1;32m"
        if status_code == 512:
            status = "\33[94m [ 512 ]\33[0m"
            fx = "\33[1;32m"
        if status_code == 520:
            status = "\33[95m [ 520 ]\33[0m"
            fx = "\33[1;32m"
        if status_code == 404:
            status = "\33[31m [ 404 ]\33[0m"
            fx = "\33[1;32m"
        if status_code == 302:
            status = "\33[94m [ 302 ]\33[0m"
            fx = "\33[1;32m"
        print(f"{fx}{status} {admin}\33[0m")
        return status

    payload = [
        '/portal.php',
        '/server/load.php',
        '/portalstb/',
        '/stalker_portal/server/load.php',
        '/c/portal.php',
    ]

    user_agents_list = [
        'Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/537.36 (KHTML, like Gecko) MAG200 stbapp ver: 4 rev: 1812 Safari/537.36',
        'Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/537.36 (KHTML, like Gecko) MAG200 stbapp ver: 2 rev: 250 Safari/537.36',
        'Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/537.36 (KHTML, like Gecko) MAG200 stbapp ver: 4 rev: 2721 Mobile Safari/537.36',
        'Mozilla/5.0 (compatible; CloudFlare-AlwaysOnline/1.0; +https://www.cloudflare.com/always-online) AppleWebKit/534.34',
        'Mozilla/5.0 (X11; Linux i686; U;rv: 1.7.13) Gecko/20070322 Kazehakase/0.4.4.1',
        'Mozilla/5.0 (X11; U; Linux 2.4.2-2 i586; en-US; m18) Gecko/20010131 Netscape6/6.01',
        'Mozilla/5.0 (X11; U; Linux i686; de-AT; rv:1.8.0.2) Gecko/20060309 SeaMonkey/1.0'
    ]

    for admin in payload:
        try:
            # Fusionner les headers
            headers = {'User-Agent': random.choice(user_agents_list)}
            headers.update(geo_params["headers"])
            
            get_request = requests.get(url + admin, 
                                     headers=headers, 
                                     proxies=geo_params["proxies"], 
                                     timeout=geo_params["timeout"],
                                     verify=geo_params["verify"])
            status_code = get_request.status_code
            result = print_status(status_code, admin)

            if result == "\33[92m [ 200 ]\33[0m" and (best_result["status"] != "\33[92m [ 200 ]\33[0m" or len(admin) < len(best_result["url"])):
                best_result["status"] = result
                best_result["url"] = admin
            if result == "\33[95m [ 401 ]\33[0m" and (best_result["status"] != "\33[95m [ 401 ]\33[0m" or len(admin) < len(best_result["url"])):
                best_result["status"] = result
                best_result["url"] = admin
            if result == "\33[94m [ 512 ]\33[0m" and (best_result["status"] != "\33[94m [ 512 ]\33[0m" or len(admin) < len(best_result["url"])):
                best_result["status"] = result
                best_result["url"] = admin

        except (requests.ConnectionError, requests.Timeout):
            print(f"\33[1;31mNo connection\33[0m for {admin}")

    rerun = input("\033[0;94m\n🔸1=Try again or \nEnter to continue: ")
    if rerun.lower() == "1":
        search_panel(url, geo_params)

while True:
    
    url = ("http://"+Host)
    print("\n")
    
    search_panel(url, geo_params)
    #time.sleep(.5)

    break

try:
	import requests
except:
	print("requests modulo errors\n")
	pip.main(['install', 'requests'])
	import requests
import random, time, datetime
import json, sys, re
import threading
import urllib.request
import socket
import hashlib
import marshal
import base64
import codecs
import pathlib

try:
	import requests
except:
	print("requests module is not loaded\nrequests module is being loaded\n")
	pip.main(['install', 'requests'])
import requests
try:
	import sock
except:
	print("sock module is not loaded\ne sock module is being loaded\n")
	pip.main(['install', 'requests[socks]'] )
	pip.main(['install', 'sock'] )
	pip.main(['install', 'socks'] )
	pip.main(['install', 'PySocks'] )
import sock
import logging
from requests.packages.urllib3.exceptions import InsecureRequestWarning
requests.packages.urllib3.util.ssl_.DEFAULT_CIPHERS="TLS_AES_128_GCM_SHA256:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_256_GCM_SHA384:TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256:TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256:TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256:TLS_ECDHE_RSA_WITH_CHACHA20_POLY1305_SHA256:TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384:TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384:TLS_ECDHE_ECDSA_WITH_AES_256_CBC_SHA:TLS_ECDHE_ECDSA_WITH_AES_128_CBC_SHA:TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA:TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA:TLS_RSA_WITH_AES_128_GCM_SHA256:TLS_RSA_WITH_AES_256_GCM_SHA384:TLS_RSA_WITH_AES_128_CBC_SHA:TLS_RSA_WITH_AES_256_CBC_SHA:TLS_RSA_WITH_3DES_EDE_CBC_SHA:TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM-SHA384:ECDHE:!COMP:TLS13-AES-256-GCM-SHA384:TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:ECDH+AESGCM:ECDH+CHACHA20:DH+AESGCM:DH+CHACHA20:ECDH+AES256:DH+AES256:ECDH+AES128:DH+AES:ECDH+HIGH:DH+HIGH:RSA+AESGCM:RSA+AES:RSA+HIGH:!aNULL:!eNULL:!MD5:!3DES"
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)
logging.captureWarnings(True)
import unicodedata
from urllib.parse import urlsplit
requests.packages.urllib3.util.ssl_.DEFAULT_CIPHERS = "TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM-SHA384:ECDHE:!COMPLEMENTOFDEFAULT"
os.system('cls' if os.name == 'nt' else 'clear')
from colorama import Fore, Back, Style
try:
    import flag
except:
    pip.main(['install', 'emoji-country-flag'])
    import flag

try:
	import androidhelper as sl4a
	ad = sl4a.Android()
except:pass

my_os = platform.system()
if (my_os == "Windows"):
    rootDir = "./"
    my_os="Wɪɴᴅᴏᴡs"
else:
    rootDir = "/sdcard/"
    my_os="Aɴᴅʀᴏɪᴅ"
my_cpu = platform.machine()
my_py = platform.python_implementation()

	
if not os.path.exists(rootDir+'Hits'):
    os.makedirs(rootDir+'Hits')
    
if not os.path.exists(rootDir+'combo'):
    os.makedirs(rootDir+'combo')

if not os.path.exists(rootDir+'Proxy'):
    os.makedirs(rootDir+'Proxy')
   
if not os.path.exists('/sdcard/sounds'):
    os.makedirs('/sdcard/sounds')

import logging
from requests.packages.urllib3.exceptions import InsecureRequestWarning

logging.captureWarnings(True)
from urllib.parse import urlsplit
requests.packages.urllib3.util.ssl_.DEFAULT_CIPHERS = "TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM-SHA384:ECDHE:!COMPLEMENTOFDEFAULT"
    

Green="\033[1;33m"
Blue="  \33[1m\33[7;49;94m"
Grey="\033[1;30m"
Reset="\033[0m"
Red="\033[1;31m"
Purple="\033[0;35m"


import time
import socket  # Importe a biblioteca socket
import requests
import urllib3
from urllib3.exceptions import InsecureRequestWarning

urllib3.disable_warnings(InsecureRequestWarning)
urllib3.util.ssl_.DEFAULT_CIPHERS = "TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM_SHA384:ECDHE:!COMP"

ses = requests.session()

#copy and pastef from another script
requests.packages.urllib3.util.ssl_.DEFAULT_CIPHERS = (
    "TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM_SHA384:ECDHE:!COMPLEMENTOFDEFAULT"
    "TLS_AES_128_GCM_SHA256:TLS_CHACHA20_POLY1305_SHA256:"
    "TLS_AES_256_GCM_SHA384:TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256:"
    "TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256:TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256:"
    "TLS_ECDHE_RSA_WITH_CHACHA20_POLY1305_SHA256:TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384:"
    "TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384:TLS_ECDHE_ECDSA_WITH_AES_256_CBC_SHA:"
    "TLS_ECDHE_ECDSA_WITH_AES_128_CBC_SHA:TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA:"
    "TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA:TLS_RSA_WITH_AES_128_GCM_SHA256:"
    "TLS_RSA_WITH_AES_256_GCM_SHA384:TLS_RSA_WITH_AES_128_CBC_SHA:"
    "TLS_RSA_WITH_AES_256_CBC_SHA:TLS_RSA_WITH_3DES_EDE_CBC_SHA:"
    "TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:"
    "TLS13-AES-256-GCM_SHA384:ECDHE:!COMP"
)


useragent = [
 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36', 
 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.77 Safari/537.36', 
 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Firefox/89.0.2', 
 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Yandex/21.6.0.757 Chrome/91.0.4472.124 Safari/537.36', 
 'Mozilla/5.0 (Linux; Android 11; SM-G975F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36', 
 'Mozilla/5.0 (X11; Linux x86_64; rv:89.0) Gecko/20100101 Firefox/89.0', 
 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.36']


try:
    import flag
except:
    pip.main(['install', 'emoji-country-flag'])
    import flag

def a(z):
	for e in z + '\n':
		sys.stdout.write(e)
		sys.stdout.flush()
		time.sleep(0.01)
a("""\n\n \033[1;37;44mPapy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3  \33[0m""")


cpm=0
cpmx=0
hitr=0
m3uon=0
m3uvpn=0
macon=0
macvpn=0
macexp=0
color=""

def echok(mac,bot,total,hitc,status_code,oran):
	global cpm,hitr,m3uon,m3uvpn,m3uonxmacon,macvpn,macvpn,macon,bib,tokenr,proxies,color,macexp,delay,geo_params
	bib=0
	cpmx=(time.time()-cpm)
	cpmx=(round(60/cpmx))
	#delay slows down the bots
	time.sleep (int(delay))
	if str(cpmx)=="0":
			cpm=cpm
	else:
				cpm=cpmx

	text ="🔹Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹv3🔹️ "       
	echo=("""\33[0m
╭─🔹\33[94mPapy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3🔹️ \33[0m    
├⍟ \33[93mScan By: \33[93m"""+str(nickn)+"""     \33[0m 
├⍟ \33[93mMy Os: \33[93m"""+my_os+"""     \33[0m  
├⍟ \33[93mMy Cpu: \33[93m"""+str(my_cpu)+"""    \33[0m
├⍟ \33[93mMy Py: \33[93m """+my_py+"""    \33[0m
├⍟ \33[93mScan Date: \33[91m"""+str(time.strftime('%d-%m-%Y'))+"""  \33[0m 
├⍟ \33[93mPanel: \33[92m"""+str(panel)+"""   \33[0m
├⍟ \33[93mPortalType: \33[92m"""+str(uzmanm)+"""   \33[0m 
├⍟ \33[93mFile: \33[93m"""+combodosya+"""  \33[0m
├⍟ \33[93mMAC: \33[92m"""+tokenr+str(mac)+"""      \33[0m
├⍟ \33[93mBots: \33[93m"""+str(bot)+""" \33[0m\33[96m CPM"""+str(cpm)+""" \33[0m \33[93mDelay:"""+str(delay)+"""s\33[0m
├⍟ \33[93mPʀᴏᴛᴏᴄᴏʟ:\33[91m HTTP\33[0m\33[32m|"""+color+str(status_code)+""" \33[32m|\33[0m
├⍟ \33[93mGeo Method: \33[32m"""+geo_params.get("description", "None")+"""   \33[0m
├⍟ \33[93mTotal: \33[93m"""+str(total)+   """\33[33m """ +str(oran)+"""% of \33[0m\033[33m"""+str(combouz)+"""   \33[0m
├⍟ \33[93mMacCheck: \33[92mON: """+str(macon)+""" \33[0m \33[91mVPN: """+str(macvpn)+"""   \33[0m 
├⍟ \33[93mM3uCheck: \33[92mON: """+str(m3uon)+""" \33[0m \33[91mOFF: """+str(m3uvpn)+"""   \33[0m
├⍟ \33[93mHits: \33[33m """+str(hitr)+"""""" +str(hitc)+""" \33[31m Exp>: """+str(expdate)+"""  \33[0m
╰⍟ \33[93mProxy: \33[33m """+str(proxydosya)+"""




""")
	
	print(echo)
	cpm=time.time()
	if status_code==200:color="\33[1m\33[32m""ᴀᴠᴀɪʟᴀʙʟᴇ : "
	if status_code==301:color="\33[1m\33[1;31m""ʀᴇᴅɪʀᴇᴄᴛ : "
	if status_code==302:color="\33[1m\33[1;31m""ᴍᴏᴠᴇᴅ ᴛᴇᴍᴘᴏʀᴀʀɪʟʏ : "
	if status_code==403:color="\33[1m\33[1;31m""Fᴏʀʙɪᴅᴅᴇɴ : "
	if status_code==404:color="\33[1m\33[1;31m""ɴᴏᴛ Fᴏᴜɴᴅ : "
	if status_code==429:color="\33[1m\33[1m\33[93m""ᴍᴀɴʏ ʀᴇqᴜᴇsᴛs : "
	if status_code==500:color="\33[1m\33[1m\33[93m""sᴇʀᴠᴇʀ Eʀʀᴏʀ : "
	if status_code==503:color="\33[1m\33[1m\33[93m""ᴜɴᴀᴠᴀɪʟᴀʙʟᴇ : "
	if status_code==512:color="\33[1m\33[1m\33[93m""Eʀʀᴏʀ : "
	if status_code==520:color="\33[1m\33[35m"       
			
bot=0
hit=0
hitr="\33[1;32m"
tokenr="\33[0m"
oran=""
def bekle(bib,vr):
	i=bib
	
	#animation = [ "[✮]","[✮✩]", "[✮✮✩]", "[✮✮✮✩]", "[✮✮✮✮✩]", "[✮✮✮✮✮✩]", "[✮✮✮✮✮✮✩]", "[✮✮✮✮✮✮✮✩]", "[✮✮✮✮✮✮✮✮✩]", "[✮✮✮✮✮✮✮✮✮✩]", "[✮✮✮✮✮✮✮✮✮✮✩]", "[✮✮✮✮✮✮✮✮✮✮✮✩]", "[✮✮✮✮✮✮✮✮✮✮✮✮✩]", "[✮✮✮✮✮✮✮✮✮✮✮✮✮✩]", "[✮✮✮✮✮✮✮✮✮✮✮✮✮✮✩]"] 
	animation = [
	"\033[38;5;051m⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡   \033[0m",
	"\033[38;5;051m⬢\033[38;5;045m⬡⬡⬡⬡⬡⬡⬡⬡⬡    \033[0m",
	"\033[38;5;051m⬢⬢\033[38;5;045m⬡⬡⬡⬡⬡⬡⬡⬡    \033[0m",
	"\033[38;5;051m⬢⬢⬢\033[38;5;045m⬡⬡⬡⬡⬡⬡⬡    \033[0m",
	"\033[38;5;051m⬢⬢⬢⬢\033[38;5;045m⬡⬡⬡⬡⬡⬡    \033[0m",
	"\033[38;5;051m⬢⬢⬢⬢⬢\033[38;5;045m⬡⬡⬡⬡⬡    \033[0m",
	"\033[38;5;051m⬢⬢⬢⬢⬢⬢\033[38;5;045m⬡⬡⬡⬡    \033[0m",
	"\033[38;5;051m⬢⬢⬢⬢⬢⬢⬢\033[38;5;045m⬡⬡⬡    \033[0m",
	"\033[38;5;051m⬢⬢⬢⬢⬢⬢⬢⬢\033[38;5;045m⬡⬡    \033[0m",
	"\033[38;5;051m⬢⬢⬢⬢⬢⬢⬢⬢⬢\033[38;5;045m⬡    \033[0m",
	"\033[38;5;051m⬢⬢⬢⬢⬢⬢⬢⬢⬢⬢    \033[0m"
    ]

	
	#for i in range(len(animation)):
	time.sleep(0.8)
	sys.stdout.write("\r"  + animation[ i % len(animation)]+'   Checking Proxy ')
	sys.stdout.flush()
	#print('\n')
	
kanalkata="2"
stalker_portal="feyzo"
def hityaz(mac,trh,real,m3ulink,m3uhost,m3uimage,durum,vpn,livelist,vodlist,serieslist,playerapi,fname,tariff_plan,ls,login,password,tariff_plan_id,bill,expire_billing_date,max_online,parent_password,stb_type,comment,country,settings_password,country_name,scountry,kanalsayisi,filmsayisi,dizisayisi):
	global hitr,hitsay
	panell=panel
	reall=real
	if 'feyzo' == 'feyzo':#try:
		simza=""
		if uzmanm=="stalker_portal/server/load.php":
			panell=str(panel)+'/stalker_portal'
			reall=real.replace('/c/','/stalker_portal/c/')
			simza="""
			
╭─⍟Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3
├⍟Billing Date """+str(bill)+"""
├⍟Expire Date """+expire_billing_date+"""
├⍟Login """+login+"""
├⍟Password """+password+"""
├⍟FullName """+fname+"""
├⍟XXX Password """+parent_password+"""
├⍟1s """+ls+"""
├⍟Tariff ID """+tariff_plan_id+"""
├⍟Tariff Plan """+tariff_plan+"""
├⍟Max Online """+max_online+"""
├⍟Stb Type """+stb_type+"""
├⍟Country """+country+"""
├⍟Settings Password """+settings_password+"""
╰─⍟Comment """+comment+""" """
		imza=f"""	
		
╭─✮{script_name} ᴾᴿᴱᴹᴵᵁᴹ
├⍟My Os:   """+my_os+"""       
├⍟My Cpu:   """+str(my_cpu)+"""    
├⍟My Py:   """+my_py+""" 
├⍟Scan By: """+str(nickn)+"""
├⍟Scan Date: """+str(time.strftime('%d-%m-%Y'))+"""
├⍟Real Url: """+str(reall)+"""
├⍟Portal type: """+str(uzmanm)+"""
├⍟Portal Url http://"""+str(panell)+"""/c/
├⍟Mac: """+str(mac)+"""
├⍟Exp: """+str(trh)+"""
├⍟Mac Status: """+str(durum)+"""
├⍟M3u: """+m3uimage+"""
├⍟Vpn: """+str(vpn)+"""
├⍟Rᴇɢɪᴏɴ: """+str(country_name)+""" """+data_server(str(scountry))+"""
├⍟GEO Method: """+geo_params.get("description", "None")+"""
╰─⍟Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3"""+str(playerapi)+""" """
		sifre=device(mac)
		
		pimza="""
╭─⍟M3u Real URl """+str(m3ulink)+"""
├⍟M3u Host: """+str(m3uhost)+"""
├⍟M3u User: """+str(mac)+"""
╰─⍟M3u Pass: """+str(sifre)+""" """
		dosya=open(rootDir+'Hits/'+str(panell)+'.txt', "a")
		dosya.write(imza+simza+pimza)
		dosya.close()
		
		#if flag.flag(scountry) !="":
		#	scountry=flag.flag(scountry)
		
		if scountry in str(m3uimage):
			m3uimage=m3uimage
		else:
			m3uimage=str(m3uimage)+" "+str(scountry)
		
		hit=hit+1
		hitr=str(hit)
		if vpn=="True":
			m3uvpn=m3uvpn+1
		else:
			m3uon=m3uon+1
		playsound('/sdcard/sounds/hit.mp3')
	#except:pass
def device(mac):
	SN=(hashlib.md5(mac.encode('utf-8')).hexdigest())
	SNENC=SN.upper() #SN
	SNCUT=SNENC[:13]#Sncut
	DEV=hashlib.sha256(mac.encode('utf-8')).hexdigest()
	DEVENC=DEV.upper() #dev1
	DEVCUT=DEVENC[:13] #dev2
	return DEVCUT
	
def data_server(server):
	try:
		if server=="None":
			return "🏳️"
		else:
			return flag.flag(server)
	except:return "🏳️"
	
def check_proxy(proxy):
	try:
		proxies = {
			'http': 'http://'+proxy,
			'https': 'http://'+proxy,
		}
		headers = {
			'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
		}
		response = requests.get('http://google.com', proxies=proxies, headers=headers, timeout=5)
		if response.status_code == 200:
			return True
	except:
		return False
	return False
	
def get_proxies():
	try:
		url = 'https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all'
		response = requests.get(url)
		if response.status_code == 200:
			proxies = response.text.split('\r\n')
			return proxies
	except:
		return []
	return []
