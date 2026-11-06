import subprocess
import re
import opratiom
import sys
import scan
try:
    n=input("[+]Enter interface:").strip()

    def interface(o):
        try:
            result=subprocess.check_output(["iwconfig", o],text=True,stderr=subprocess.STDOUT)
            m=re.search(r"\bMode:([A-Za-z]+)", result)
            print(m.group(1))
            if m:
                return m.group(1)
            else:
             # If the command succeeded but the regex couldn't find the word "Mode:"
                return "Unknown"
        except subprocess.CalledProcessError:
            print("Device not found")

    subprocess.run(["sudo", "airmon-ng", "check", "kill"])
    v=interface(n)
    if v=="Monitor":
        print(f"[✓] Card is already in {n} mode. Skipping airmon-ng start.")
        sc=scan.scan(n)
        if sc==1:
            opratiom.opration(n)
        else:
            print("Scan stop error")    
    elif v=="Managed":    
        b=subprocess.run(["sudo", "airmon-ng", "start", n]).returncode
        if b==0:
           sc=scan.scan(n) 
           if sc==1:
               opratiom.opration(n)
           else:
               print("Scan stop error") 
                            
               
except KeyboardInterrupt:
    print("\n[!] Script stopped by user. Exiting cleanly...")
    sys.exit(0)

                                                                                 
        
        
   




