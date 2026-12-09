# Password Entropy & Breach Auditor
A security utility evaluating password strength via Shannon Entropy and privacy-preserving breach detection.

## How it works
- **Shannon Entropy:** Measures brute-force resistance in bits.
- **k-Anonymity:** Hashes the password locally, sending only the first 5 SHA-1 characters to the API. Your full password never leaves your machine.
