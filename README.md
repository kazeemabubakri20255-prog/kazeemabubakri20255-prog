<img align="right" width="132" src="assets/mark.svg" alt="Split-shield mark with a scan line sweeping down it">

### Kazeem Abubakri

Computer Science student at the University of Lagos, working toward application security.

I study how software fails under adversarial input, then write down what I found:
the flaw in the code, the request that exploits it, and the change that closes it.
Most of what is here comes from isolated labs. Every target was deliberately vulnerable, provided for practice, or my own.

Lagos, Nigeria

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/access-control-dark.svg">
  <img src="assets/access-control-light.svg" alt="Animated sequence diagram: an IDOR request returns another user's basket with 200 OK; with a server-side ownership check the same request returns 403 Forbidden." width="600">
</picture>

---

#### Focus

**Web application security.** Authentication and session handling, broken access control
(IDOR / BOLA, missing server-side role checks), injection, and the gap between what a
frontend hides and what an API actually enforces.

**Offensive testing in authorized labs.** Enumeration, exploitation, and post-exploitation
against intentionally vulnerable Linux hosts, with the emphasis on understanding *why*
each step works rather than which module to run.

**Mobile application analysis.** Static review of Android packages: manifest exposure,
exported components, storage, and signing.

**Reporting.** A finding is only useful if someone else can reproduce it and fix it.
Each write-up below records the evidence, the root cause, the impact, and the remediation.

---

#### Selected work

**[SENTRIX](https://github.com/kazeemabubakri20255-prog/sentrix)**
An open-source web application security assessment platform. It runs passive, non-destructive checks
only against sites whose ownership has been proven with a DNS TXT record, records the evidence for every
result, and turns each run into a PDF report. The scanning engine has 31 checks behind an SSRF-safe
network layer: URLs are parsed strictly, only public addresses are allowed, the resolved IP is pinned and every redirect is re-validated.
A check never passes by default: if it can't observe what it needs, it reports `NOT_TESTED` or `ERROR`.
Scanner workers hold no database credentials. The repo includes 13 architecture decision records and 266 tests across the engine, API, worker and web app.
`Python` `FastAPI` `PostgreSQL` `Celery` `Next.js` `TypeScript` `Docker`

**[bola-probe](https://github.com/kazeemabubakri20255-prog/bola-probe)**
A Python CLI that tests APIs for broken object-level authorization (OWASP API1:2023).
It replays each object request as its owner and as every other identity, then compares the responses
to separate real leaks from refusals and from "200 with an error body" cases that need a human look.
It's read-only by default, ships with a local demo API in vulnerable and fixed modes,
and CI runs a test matrix plus an end-to-end scan against the demo.
`Python` `httpx` `pytest` `GitHub Actions`

**[metasploitable2-pentest-report](https://github.com/kazeemabubakri20255-prog/metasploitable2-pentest-report)**
Full internal penetration test of Metasploitable 2, structured on PTES.
15 findings rated by severity, each with proof of concept, impact, and remediation:
the vsftpd 2.3.4 and UnrealIRCd backdoors, Samba `usermap_script`, distcc RCE, default credentials
across SSH, MySQL, Tomcat and VNC, and injection in the hosted web apps.
`Nmap` `Metasploit` `Kali Linux` `VirtualBox`

**[owasp-juice](https://github.com/kazeemabubakri20255-prog/owasp-juice)**
Web application assessment of OWASP Juice Shop and DVWA, run locally in Docker.
Login bypass through SQL injection (manual testing succeeded where `sqlmap` did not),
DOM-based XSS, horizontal IDOR on shopping baskets, and an admin API endpoint with no
server-side role check behind a frontend that only *appeared* to block it.
`Burp Suite` `sqlmap` `Docker` `FoxyProxy`

**[dvwa-practice](https://github.com/kazeemabubakri20255-prog/dvwa-practice)**
Source-level walkthroughs of DVWA. For command injection, CSRF, file inclusion, SQL injection
and blind SQL injection, each difficulty level is read as code: what the defence does,
why the payload gets past it, and what the *Impossible* level does correctly.

**[post-exploit](https://github.com/kazeemabubakri20255-prog/post-exploit/tree/main/linux-post-exploitation-report)**
Linux post-exploitation on Metasploitable 2 after initial access through CVE-2011-2523:
host and account enumeration, SUID/SGID review, permissions on `/etc/passwd` and `/etc/shadow`,
and a cron-based persistence demonstration with cleanup.

**[MobSF](https://github.com/kazeemabubakri20255-prog/MobSF)**
Static analysis of the DIVA Android app with MobSF: debuggable build, exported content
provider and activities, raw SQL, insecure storage, and v1-only debug signing.
Each scanner result was checked against the evidence and treated as an indicator, not a confirmed exploit.

**[wireshark](https://github.com/kazeemabubakri20255-prog/wireshark)**
A packet-level trace of one web request through DNS, TCP, plaintext HTTP and TLS 1.3,
recorded as it actually happened: resolver retries, IPv6-to-IPv4 fallback, and SNI
visible before encryption begins.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/request-trace-dark.svg">
  <img src="assets/request-trace-light.svg" alt="Animated sequence diagram of one web request: DNS queries, TCP handshake, plaintext HTTP, then a TLS 1.3 handshake with SNI visible before application data is encrypted." width="600">
</picture>

**[wifi-scanner-logger](https://github.com/kazeemabubakri20255-prog/wifi-scanner-logger)**
Passive Wi-Fi logger for unrooted Android, written in Python on Termux.
Polls `termux-wifi-scaninfo`, stores each scan in SQLite, and flags access points that appear or disappear between scans.
`Python` `SQLite` `Termux:API`

**[social-engineering-lab](https://github.com/kazeemabubakri20255-prog/social-engineering-lab)**
Social engineering assessment against a fictional company in an isolated lab: a GoPhish campaign
through sandboxed SMTP, OSINT-based pretexting mapped to MITRE ATT&CK T1598, and awareness training material.

---

#### Notes and write-ups

<!--
  Add new entries at the top. One line each:
  - YYYY-MM · [Title](link) · what it covers in one clause
-->

- 2026-10 · [Linux post-exploitation report (PDF)](https://github.com/kazeemabubakri20255-prog/post-exploit/blob/main/linux-post-exploitation-report/report/Linux_Post-Exploitation_Practical_Report.pdf) · privilege and persistence review after root access
- 2026-09 · [Metasploitable 2 penetration test](https://github.com/kazeemabubakri20255-prog/metasploitable2-pentest-report) · 15 findings, PTES structure
- 2026-09 · [DVWA: SQL injection, Low to Impossible](https://github.com/kazeemabubakri20255-prog/dvwa-practice/blob/main/05-sql-injection.md) · how each defence fails, and the one that holds
- 2026-09 · [Network traffic flow analysis](https://github.com/kazeemabubakri20255-prog/wireshark) · DNS → TCP → HTTP → TLS 1.3

Ongoing logs:
[100 days of Kali tools](https://github.com/kazeemabubakri20255-prog/100-days-of-kali-tools) (origin, internals, and failure modes of one tool per day) ·
[OverTheWire Bandit](https://github.com/kazeemabubakri20255-prog/bandit-pracrice) (34 levels written up)

---

#### Tools and languages

Used in published work:

- **Security testing:** Burp Suite, sqlmap, Nmap, Metasploit Framework, MobSF, Wireshark, GoPhish
- **Languages:** Python, TypeScript, Bash, JavaScript, HTML/CSS, SQL
- **Backend and web:** FastAPI, PostgreSQL, Celery, Next.js, Docker Compose
- **Engineering:** pytest, Ruff, GitHub Actions, Git
- **Environments:** Kali Linux, Oracle VirtualBox (host-only lab networks), Docker, Termux on Android

Currently learning:

- **C** and **data structures and algorithms**
- **API security testing,** beyond the access-control checks bola-probe automates
- **ISC2 Certified in Cybersecurity (CC)**, in progress

---

#### How I work

I want to know how a system works before I decide how it breaks.
A scanner result is a lead, not a finding. A payload that works on *Low* matters less
than knowing exactly which line of code the *High* level changed.
And a vulnerability isn't understood until I can explain the fix.

---

#### Recognition

Winner, FORTIFY 2026 Security Challenge, NITHUB Cybersecurity Community, University of Lagos (December 2026)

---

[GitHub](https://github.com/kazeemabubakri20255-prog) · [LinkedIn](https://www.linkedin.com/in/kazeem-abubakri-9b8209386)
