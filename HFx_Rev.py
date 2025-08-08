#!/usr/bin/env python3
#DEV TELEGRAM : @HFX80
_A='utf-8'
import os,sys,subprocess,threading,requests,ipaddress,time,json
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
def HFxPac(package):subprocess.check_call([sys.executable,'-m','pip','install',package,'--quiet'])
try:import charset_normalizer,requests;from colorama import init,Fore,Style
except ImportError:
	print('Installing required packages...')
	try:HFxPac('charset-normalizer');HFxPac('requests');HFxPac('colorama');import charset_normalizer,requests;from colorama import init,Fore,Style;print('Packages installed successfully!')
	except:print('Failed to install packages');sys.exit(1)
init()
class HFxRevIPS:
	def __init__(A):A.api_url='https://api.hex80.net/reverse-ip-lookup';A.timeout=30;A.good_ips=[];A.failed_ips=[];A.all_domains=[];A.processed=0;A.total=0;A.lock=threading.Lock();A.stop_flag=threading.Event();print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════╗");print(f"║{Fore.RED} ██╗  ██╗███████╗██╗  ██╗    ██████╗ ███████╗██╗   ██╗{Fore.CYAN}║");print(f"║{Fore.RED} ██║  ██║██╔════╝╚██╗██╔╝    ██╔══██╗██╔════╝██║   ██║{Fore.CYAN}║");print(f"║{Fore.RED} ███████║█████╗   ╚███╔╝     ██████╔╝█████╗  ██║   ██║{Fore.CYAN}║");print(f"║{Fore.RED} ██╔══██║██╔══╝   ██╔██╗     ██╔══██╗██╔══╝  ╚██╗ ██╔╝{Fore.CYAN}║");print(f"║{Fore.RED} ██║  ██║██║     ██╔╝ ██╗    ██║  ██║███████╗ ╚████╔╝ {Fore.CYAN}║");print(f"║{Fore.RED} ╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝    ╚═╝  ╚═╝╚══════╝  ╚═══╝  {Fore.CYAN}║");print(f"╠══════════════════════════════════════════════════════╣");print(f"║{Fore.YELLOW}            REVERSE IP DOMAIN HUNTER                  {Fore.CYAN}║");print(f"║{Fore.MAGENTA}                  Private Edition                     {Fore.CYAN}║");print(f"║{Fore.GREEN}                  Telegram: @HEX80                    {Fore.CYAN}║");print(f"╚══════════════════════════════════════════════════════╝{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.CYAN}*{Fore.WHITE}] Tool: {Fore.YELLOW}HFx Reverse IPs{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.CYAN}*{Fore.WHITE}] Version: {Fore.GREEN}1.0{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.CYAN}*{Fore.WHITE}] Threads: {Fore.RED}50{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.CYAN}*{Fore.WHITE}] Timeout: {Fore.YELLOW}30s{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.CYAN}*{Fore.WHITE}] Contact: {Fore.GREEN}@HEX80{Style.RESET_ALL}\n")
	def HFxIP4V(A,ip):
		try:ipaddress.IPv4Address(ip.strip());return True
		except:return False
	def HFxFILEIPS(E,filename):
		try:
			with open(filename,'rb')as F:B=F.read();C=charset_normalizer.from_bytes(B).best();G=str(C)if C else B.decode(_A,errors='ignore')
			D=[]
			for H in G.split('\n'):
				A=H.strip()
				if A and E.HFxIP4V(A):D.append(A)
			return D
		except:return[]
	def HFxREVERSELOOKP(A,ip):
		G='API key usage limit reached';B=ip
		if A.stop_flag.is_set():return
		try:
			F=requests.get(A.api_url,params={'ip':B},timeout=A.timeout,headers={'User-Agent':'HFx-ReverseIP/2.0'})
			if F.status_code==200:
				C=F.json()
				if G in str(C)or C.get('error')==G:A.stop_flag.set();print(f"\n\n{Fore.RED}{'═'*60}{Style.RESET_ALL}");print(f"{Fore.YELLOW}[{Fore.RED}LIMIT{Fore.YELLOW}] {Fore.WHITE}API Usage Limit Reached!{Style.RESET_ALL}");print(f"{Fore.RED}{'═'*60}{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.YELLOW}!{Fore.WHITE}] {Fore.CYAN}Hello! You have consumed your entire daily package{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.YELLOW}!{Fore.WHITE}] {Fore.CYAN}Wait for tomorrow or contact us to buy more{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.CYAN}TELEGRAM{Fore.WHITE}] {Fore.WHITE}@HEX80{Style.RESET_ALL}");print(f"{Fore.RED}{'═'*60}{Style.RESET_ALL}\n");return
				D=C.get('domain_list',[])
				if D:
					E=[f"https://{A}"for A in D]
					with A.lock:
						A.good_ips.append(B);A.all_domains.extend(E);A.HFxSaveMeta(B,E);A.processed+=1;print(f"\n{Fore.WHITE}[{Fore.GREEN}+{Fore.WHITE}] {Fore.CYAN}IP: {Fore.YELLOW}{B} {Fore.WHITE}| {Fore.GREEN}Found {len(D)} domains{Style.RESET_ALL}")
						for H in E:print(f"{Fore.GREEN}    > {H}{Style.RESET_ALL}")
						print(f"{Fore.BLUE}{'─'*50}{Style.RESET_ALL}")
				else:
					with A.lock:A.failed_ips.append(B);A.processed+=1;print(f"{Fore.WHITE}[{Fore.RED}-{Fore.WHITE}] {Fore.YELLOW}{B} {Fore.RED}- No domains found{Style.RESET_ALL}")
			else:
				with A.lock:A.failed_ips.append(B);A.processed+=1;print(f"{Fore.WHITE}[{Fore.RED}!{Fore.WHITE}] {Fore.YELLOW}{B} {Fore.RED}- API Error{Style.RESET_ALL}")
		except Exception as I:
			if A.stop_flag.is_set():return
			with A.lock:A.failed_ips.append(B);A.processed+=1;print(f"{Fore.WHITE}[{Fore.RED}×{Fore.WHITE}] {Fore.YELLOW}{B} {Fore.RED}- Connection failed{Style.RESET_ALL}")
	def HFxSaveMeta(C,ip,domains):
		try:
			with open('Ips_Good.txt','a',encoding=_A)as A:A.write(f"{ip}\n")
			with open('Domains.txt','a',encoding=_A)as A:
				for B in domains:A.write(f"{B}\n")
		except:pass
	def HFxSaveMetaFF(A):
		try:
			with open('Ips_Faild.txt','w',encoding=_A)as B:
				for C in A.failed_ips:B.write(f"{C}\n")
		except:pass
	def HFxCOF(A):0
	def HFxSPS(A):
		while A.processed<A.total and not A.stop_flag.is_set():
			with A.lock:D=A.processed/A.total*100;B=30;C=int(B*A.processed//A.total);E=f"{Fore.GREEN}{'█'*C}{Fore.WHITE}{'░'*(B-C)}{Style.RESET_ALL}";print(f"\r{Fore.WHITE}[{Fore.CYAN}SCAN{Fore.WHITE}] {E} {Fore.YELLOW}{D:.1f}%{Fore.WHITE} | {Fore.GREEN}Good: {len(A.good_ips)}{Fore.WHITE} | {Fore.RED}Failed: {len(A.failed_ips)}{Style.RESET_ALL}",end='',flush=True)
			time.sleep(.5)
	def HFxRUNBOT(A):
		try:
			B=input(f"{Fore.WHITE}[{Fore.CYAN}?{Fore.WHITE}] Enter IP file name: {Fore.YELLOW}").strip();print(Style.RESET_ALL,end='')
			if not os.path.exists(B):print(f"{Fore.WHITE}[{Fore.RED}!{Fore.WHITE}] File '{Fore.YELLOW}{B}{Fore.WHITE}' not found{Style.RESET_ALL}");return
			C=A.HFxFILEIPS(B)
			if not C:print(f"{Fore.WHITE}[{Fore.RED}!{Fore.WHITE}] No valid IPv4 addresses found{Style.RESET_ALL}");return
			A.total=len(C);print(f"{Fore.WHITE}[{Fore.GREEN}✓{Fore.WHITE}] Loaded {Fore.CYAN}{A.total}{Fore.WHITE} valid IPs{Style.RESET_ALL}");print(f"\n{Fore.YELLOW}{'═'*60}{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.GREEN}>{Fore.WHITE}] Starting reverse lookup with {Fore.RED}50 threads{Fore.WHITE}...{Style.RESET_ALL}");print(f"{Fore.YELLOW}{'═'*60}{Style.RESET_ALL}\n");E=threading.Thread(target=A.HFxSPS,daemon=True);E.start()
			with ThreadPoolExecutor(max_workers=50)as D:
				F=[D.submit(A.HFxREVERSELOOKP,B)for B in C]
				for G in as_completed(F):
					if A.stop_flag.is_set():D.shutdown(wait=False);return
					try:G.result()
					except:pass
			if not A.stop_flag.is_set():print(f"\n{Fore.YELLOW}{'═'*60}{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.GREEN}✓{Fore.WHITE}] {Fore.CYAN}Scan completed successfully!{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.GREEN}+{Fore.WHITE}] Good IPs: {Fore.GREEN}{len(A.good_ips)}{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.RED}-{Fore.WHITE}] Failed IPs: {Fore.RED}{len(A.failed_ips)}{Style.RESET_ALL}");print(f"{Fore.WHITE}[{Fore.CYAN}*{Fore.WHITE}] Total Domains Found: {Fore.MAGENTA}{len(A.all_domains)}{Style.RESET_ALL}");A.HFxSaveMetaFF();print(f"\n{Fore.WHITE}[{Fore.YELLOW}FILES{Fore.WHITE}] Results saved to:{Style.RESET_ALL}");print(f"    {Fore.GREEN}> Ips_Good.txt {Fore.WHITE}({Fore.GREEN}{len(A.good_ips)}{Fore.WHITE} IPs){Style.RESET_ALL}");print(f"    {Fore.GREEN}> Domains.txt {Fore.WHITE}({Fore.MAGENTA}{len(A.all_domains)}{Fore.WHITE} domains){Style.RESET_ALL}");print(f"    {Fore.RED}> Ips_Faild.txt {Fore.WHITE}({Fore.RED}{len(A.failed_ips)}{Fore.WHITE} IPs){Style.RESET_ALL}");print(f"\n{Fore.GREEN}[{Fore.YELLOW}!{Fore.GREEN}] Happy domain hunting! Keep grinding Team HFx !{Style.RESET_ALL}\n")
		except:print(f"{Fore.RED}Not Found File")
if __name__=='__main__':tool=HFxRevIPS();tool.HFxRUNBOT()