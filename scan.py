import subprocess
import signal
import time
def scan(i):
    ask=input("Can you want to scan (y or n)").strip().lower()
    if ask=="y":
        t=int(input("[+]Enterscan time in second: ").strip())
        process = subprocess.Popen(["sudo", "airodump-ng",f"{i}"])
        time.sleep(t)
        #Simulate pressing 'Ctrl+C' inside that background tool        
        process.send_signal(signal.SIGINT) 
        #Wait for the process to fully close up its files on disk
        a=process.wait()
         #In Python, an exit caused by SIGINT returns -2 (or -signal.SIGINT)
        if a==-2 or a==0:
             return 1
        else:
            return 0
        
    if ask=="n":
        return 1                               
            
           
            
              
            
