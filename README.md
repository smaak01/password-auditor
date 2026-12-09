# Password Entropy & Breach Auditor

A Python command-line tool that quantifies password resilience using Shannon Entropy and verifies breach exposure through the HaveIBeenPwned API using a privacy-preserving k-Anonymity model. Built with secure coding practices, including masked input handling and local-only hash comparison, ensuring credentials never transmit in plaintext.

## 📸 Proof of Concept
![Terminal Execution Demo](assets/demo.png)

## 🛡️ Security Architecture
- **Shannon Entropy:** Quantifies password resistance in bits ($E = L \times \log_2(R)$), moving beyond simple regex length rules.
- **k-Anonymity Privacy:** Integrates with the HaveIBeenPwned API by transmitting only the first 5 characters of a SHA-1 hash. Plaintext credentials and full hashes never leave the host.
- **Secure Design:** Utilizes `getpass` to prevent terminal echo, protecting against shoulder-surfing and log exposure.

## 🚀 Setup
```bash
git clone https://github.com/smaak01/password-auditor.git
cd password-auditor
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python auditor.py
