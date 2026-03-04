CAPTCHA Architecture

Introduction

CAPTCHA stands for **Completely Automated Public Turing Test to Tell Computers and Humans Apart**.

It is a security mechanism used by websites to determine whether the user is a human or an automated bot.

CAPTCHA prevents bots from performing automated actions such as:

* Creating fake accounts
* Spamming forms
* Scraping websites



## Components of CAPTCHA System

A typical CAPTCHA system consists of the following components:

1. CAPTCHA Generator
2. Distortion Engine
3. User Interface
4. Verification System


## Architecture Diagram

User Request
│
▼
CAPTCHA Generator
│
▼
Distortion Engine
│
▼
Display CAPTCHA to User
│
▼
User Input
│
▼
Verification System
│
▼
Human or Bot Decision



## Working of CAPTCHA

1. A user requests access to a webpage.
2. The system generates a random CAPTCHA challenge.
3. The CAPTCHA is distorted so that bots cannot easily recognize it.
4. The user enters the characters they see.
5. The system verifies the input.
6. If correct, the user is allowed access.



## Types of CAPTCHA

Common CAPTCHA types include:

* Text-based CAPTCHA
* Image selection CAPTCHA
* reCAPTCHA ("I am not a robot")
* Puzzle CAPTCHA



## Conclusion

CAPTCHA acts as a simple but effective method to differentiate humans from automated bots, improving website security.
