import math, re, hashlib, requests, getpass

def calculate_entropy(password):
    pool=0
    if re.search(r"[a-z]", password): pool+= 26
    if re.search(r"[A-Z]", password): pool+= 26
    if re.search(r"[0-9]", password): pool+= 10
    if re.search (r"[^a-zA-Z0-9]", password): pool+= 32
    return round(len(password) * math.log2(pool), 2) if pool > 0 else 0

def check_breach(password):
    sha1: hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")

    if response.status_code == 200:
        for line in response.txt.splitlines():
            if line.startswith(suffix):
                return line.split(':')[1]
    return 0

if __name__== "__main__":
    pw=getpass.getpass("Enter password to audit: ")
    print(f"ENtropy: {calculate_entropy(pw)} bits")
    leaks = check_breach(pw)
    print(f"Breach Status: {'EXPOSED (' + leaks + ' leaks)' if leaks != '0' else 'SAFE'}")
    


