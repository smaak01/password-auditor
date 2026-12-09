import math
import re
import hashlib
import requests
import getpass

def calculate_entropy(password):
    """Calculates password strength in bits using Shannon Entropy."""
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"[0-9]", password): pool += 10
    if re.search(r"[^a-zA-Z0-9]", password): pool += 32
    return round(len(password) * math.log2(pool), 2) if pool > 0 else 0

def check_breach(password):
    """Checks the HaveIBeenPwned API using k-Anonymity (SHA-1 prefixing)."""
    # 1. Generate SHA-1 hash locally
    sha1 = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]

    try:
        # 2. Query API with prefix only (first 5 chars)
        response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=5)
        
        if response.status_code == 200:
            # 3. Search response body locally for matching suffix
            for line in response.text.splitlines():
                returned_suffix, count = line.split(':')
                if returned_suffix == suffix:
                    return count
        return "0"
    except requests.exceptions.RequestException:
        return "ERROR"

if __name__ == "__main__":
    pw = getpass.getpass("Enter password to audit: ")
    print(f"Entropy: {calculate_entropy(pw)} bits")
    
    leaks = check_breach(pw)
    
    if leaks == "ERROR":
        print("Breach Status: UNKNOWN (Network error connecting to API)")
    elif leaks != "0":
        print(f"Breach Status: EXPOSED ({leaks} leaks found in public breaches)")
    else:
        print("Breach Status: SAFE (No leaks found)")