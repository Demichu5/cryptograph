# Crypto Experiments - Time-Based Dynamic Encryption

A Python-based implementation of a symmetric encryption algorithm that utilizes temporal entropy for dynamic key generation. The project demonstrates a method to prevent static key analysis by tying the encryption process to real-time system parameters.

---
```
### 1. Overview
This experiment focuses on a "Time-based One-Time Pad" (OTP) concept.
The core objective is to ensure that the same input text produces different ciphertexts
depending on the exact time of encryption, significantly complicating statistical analysis and pattern recognition.
```
---
```
### 2. Key Features
- Dynamic Key Generation: The encryption key is not stored but calculated in real-time based on the current day, month, and hour.
- Time-Based Entropy: A shift in time (e.g., from 13:59 to 14:01) results in a completely different encryption key and resulting hash.
- Reversible Logic: Mathematical consistency between the hash and unHash functions allows for full data recovery as long as the time-based key remains synchronized.
```
---
```
### 3. Technical Implementation

Key Derivation Logic:
The 'getCrypt' function calculates the key using the following formula:
Key = Day * Month * Hour

Encryption Process (hash):
- Iterates through each character of the input string.
- Converts character to its Unicode point (ord).
- Applies the formula: ((UnicodeValue + Key) * 7).
- Returns an array of integers representing the ciphertext.

Decryption Process (unHash):
- Reverses the encryption formula: (CipherValue / 7) - Key.
- Converts the resulting integer back to a character (chr).
- Joins the characters back into the original string.
```
---
```
### 4. Project Structure
- getCrypt(): Generates the integer key based on the current system clock.
- hash(text, key): Performs the forward encryption transformation.
- unHash(text, key): Performs the reverse decryption transformation.
```
---
```
### 6. Limitations and Security Notes
- Synchronization: Since the key changes every hour, the sender and receiver must operate within the same hourly window to successfully decrypt messages.
- Experimental Nature: This is a cryptographic experiment intended for educational purposes and does not replace standardized encryption protocols (like AES) for production environments.
```
---
Created by Demichu5
