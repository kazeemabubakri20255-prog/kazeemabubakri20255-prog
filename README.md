<img align="right" width="132" src="assets/mark.svg" alt="Split-shield mark with a scan line sweeping down it">

### Kazeem Abubakri

Computer Science student at the University of Lagos, working in application and API security.

I investigate how software fails under adversarial input, build tools that test for those failures,
and write up what I find: the flaw, the request that exploits it, and the change that closes it.
A scanner result is a lead, not a finding, and a vulnerability isn't understood until I can explain the fix.
All testing here was done in isolated labs against targets that were deliberately vulnerable, provided for practice, or my own.

Lagos, Nigeria · [Portfolio](https://kazeem-abubakri.netlify.app) · [CV](https://kazeem-abubakri.netlify.app/kazeem-abubakri-cv.pdf)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/access-control-dark.svg">
  <img src="assets/access-control-light.svg" alt="Animated sequence diagram: an IDOR request returns another user's basket with 200 OK; with a server-side ownership check the same request returns 403 Forbidden." width="600">
</picture>

---

#### Focus

**Web application and API security.** Broken access control (BOLA/IDOR, missing server-side role checks),
injection, authentication, and the gap between what a frontend hides and what an API actually enforces.

**Vulnerability assessment and penetration testing.** Enumeration, exploitation and post-exploitation against
intentionally vulnerable hosts, with the emphasis on why each step works rather than which module to run.

**Network and Linux security.** Reading protocols at the packet level, and how Linux permissions, SUID binaries
and scheduled tasks are used and misused after access.

**Mobile application security.** Static review of Android packages: manifest exposure, exported components,
storage and signing.

**Technical reporting.** A finding is only useful if someone else can reproduce it and fix it.

---

#### Selected projects

**[SENTRIX](https://github.com/kazeemabubakri20255-prog/sentrix)**: open-source web security assessment platform<br>
*Problem:* automated scanners are easy to point at sites you don't own, and they report "pass" for things they never checked.<br>
*How:* scans run only against targets whose ownership is proven with a DNS TXT record. A 31-check passive engine
sits behind an SSRF-safe network layer that parses URLs strictly, allows only public addresses, pins the resolved IP
and re-validates every redirect. Scanner workers hold no database credentials. Each run becomes a PDF report.<br>
*Notable:* a check never passes by default: if it can't observe what it needs, it reports `NOT_TESTED` or `ERROR`,
and the score always shows its coverage. The repo has 13 architecture decision records and 266 tests.<br>
`Python` `FastAPI` `PostgreSQL` `Celery` `Next.js` `TypeScript` `Docker`

**[bola-probe](https://github.com/kazeemabubakri20255-prog/bola-probe)**: API authorization tester<br>
*Problem:* broken object-level authorization (OWASP API1:2023) returns a normal `200 OK`, so scanners miss it.<br>
*How:* replays each object request as its owner and as every other identity, then compares the responses to
separate leaks from refusals and from "200 with an error body" cases that need a human look.<br>
*Notable:* read-only by default, tokens are read from the environment, owner-only markers catch leaks
in reshaped responses, and findings export as SARIF for GitHub code scanning or as Markdown report drafts
with credentials redacted. CI runs a Python 3.10–3.13 test matrix plus an end-to-end scan against a demo API.<br>
`Python` `httpx` `pytest` `GitHub Actions`

**[secheaders](https://github.com/kazeemabubakri20255-prog/secheaders)**: HTTP security header auditor<br>
*Problem:* missing or weak response headers (HSTS, CSP, framing, cookie flags) are easy to ship and easy to miss.<br>
*How:* one read-only request; grades each header and `Set-Cookie` flag as pass, warn or fail, scores the site A–F,
and exits non-zero so it can gate a CI pipeline. Also runs as a [web app](https://secheaders.netlify.app)
whose server-side fetcher is hardened against SSRF: every resolved address checked, the connection pinned
to it, and every redirect re-validated.<br>
`Python` `JavaScript` `Netlify Functions` `pytest` `GitHub Actions`

**[reconcile](https://github.com/kazeemabubakri20255-prog/reconcile)**: scanner output to one report<br>
*Problem:* after an engagement, testers merge Nmap, Nuclei, Burp and ZAP output by hand and rewrite the same advice every time.<br>
*How:* a Go engine parses and deduplicates the scans into one versioned JSON format; a Python layer maps findings
to MITRE ATT&CK and renders an HTML or Markdown report with a blue-team detection section for each finding.<br>
*Notable:* duplicates merge only on the same host plus the same CVE or check, hosts named differently by each tool
are recognised as one, and enrichment comes from curated data files rather than guesswork.<br>
`Go` `Python` `Jinja2` `MITRE ATT&CK` `pytest` `GitHub Actions`

**[ledgerline](https://github.com/kazeemabubakri20255-prog/ledgerline)**: vulnerable API lab<br>
*Problem:* practice targets for API security rarely show the fix next to the flaw, or prove that the fix holds.<br>
*How:* a fictional wallet API with one challenge for each OWASP API Security Top 10 (2023) risk, from BOLA and
forged JWTs to SSRF and unsigned payment webhooks. A `secure` mode closes every one in the same codebase.<br>
*Notable:* tests run every exploit against both modes, and CI starts both Docker containers and exploits them
over HTTP. Write-ups explain each exploit and fix. Runs only on localhost, as a non-root container.<br>
`Python` `FastAPI` `SQLite` `JWT` `Docker` `pytest` `GitHub Actions`

**[scope-check](https://github.com/kazeemabubakri20255-prog/scope-check)**: bug bounty scope checker<br>
*Problem:* testing an asset that isn't in a program's scope breaks its rules, and scope lists are easy to misread.<br>
*How:* reads a HackerOne scope CSV or a plain list and marks each URL, host or IP in scope, out of scope or not listed,
naming the entry that decided it. `--filter` drops out-of-scope hosts from recon output in a pipeline.<br>
*Notable:* conservative by design: exclusions always win, `*.example.com` doesn't cover the apex, paths match whole
segments, and hostnames are never resolved to match an IP range. No dependencies; it never contacts a target.<br>
`Python` `pytest` `GitHub Actions`

**[vampi-api-security-lab](https://github.com/kazeemabubakri20255-prog/vampi-api-security-lab)**: API security assessment<br>
A hands-on assessment of the VAmPI vulnerable API: account takeover through an unauthorized password change,
mass assignment to self-grant admin, BOLA on object reads, an unauthenticated debug endpoint leaking every
plaintext password, and username enumeration. Five findings mapped to the OWASP API Top 10 (2023),
all confirmed by hand with curl.<br>
`API security` `OWASP API Top 10` `BOLA` `Docker`

**[metasploitable2-pentest-report](https://github.com/kazeemabubakri20255-prog/metasploitable2-pentest-report)**: internal penetration test<br>
A PTES-structured assessment of Metasploitable 2: 15 findings rated by severity, each with proof of concept,
impact and remediation, including the vsftpd 2.3.4 and UnrealIRCd backdoors, Samba `usermap_script`, distcc RCE, and default
credentials on SSH, MySQL, Tomcat and VNC. Screenshot evidence sits inline with each finding, along with what the target's own logs recorded.<br>
`Nmap` `Metasploit` `Kali Linux` `VirtualBox`

**[owasp-juice](https://github.com/kazeemabubakri20255-prog/owasp-juice)**: web application assessment<br>
OWASP Juice Shop and DVWA, run locally in Docker: SQL injection login bypass (found by hand after `sqlmap` missed it),
DOM-based XSS, IDOR on shopping baskets, an admin API with no server-side role check behind a frontend that only
*appeared* to block it, command injection and an unrestricted file upload leading to code execution.<br>
`Burp Suite` `sqlmap` `Docker`

**[dvwa-practice](https://github.com/kazeemabubakri20255-prog/dvwa-practice)**: vulnerabilities read as code<br>
Command injection, CSRF, file inclusion, SQL injection and blind SQL injection at every DVWA level: what each
defence does, why the payload gets past it, and what the *Impossible* level does correctly.

**[MobSF](https://github.com/kazeemabubakri20255-prog/MobSF)**: Android static analysis<br>
The DIVA app reviewed with MobSF: debuggable build, exported content provider and activities, raw SQL,
insecure storage and v1-only debug signing. Each scanner result was checked against the evidence before being reported.

---

#### Additional projects

**Penetration testing and labs**
- [post-exploit](https://github.com/kazeemabubakri20255-prog/post-exploit): Linux post-exploitation on Metasploitable 2 after access through CVE-2011-2523, covering SUID/SGID review, credential-file permissions, and cron persistence demonstrated and cleaned up
- [social-engineering-lab](https://github.com/kazeemabubakri20255-prog/social-engineering-lab): lab-only GoPhish campaign through sandboxed SMTP, OSINT pretexting mapped to MITRE ATT&CK T1598, and awareness training material

**Network security**
- [wireshark](https://github.com/kazeemabubakri20255-prog/wireshark): one web request traced through DNS, TCP, plaintext HTTP and TLS 1.3 as it actually happened, with resolver retries, IPv6-to-IPv4 fallback and SNI visible before encryption
- [wifi-scanner-logger](https://github.com/kazeemabubakri20255-prog/wifi-scanner-logger): passive Wi-Fi logger for unrooted Android (Python, SQLite, Termux:API). An early utility; a field-name bug is documented in its README.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/request-trace-dark.svg">
  <img src="assets/request-trace-light.svg" alt="Animated sequence diagram of one web request: DNS queries, TCP handshake, plaintext HTTP, then a TLS 1.3 handshake with SNI visible before application data is encrypted." width="600">
</picture>

**Learning and research**
- [kali-tool-deep-dives](https://github.com/kazeemabubakri20255-prog/kali-tool-deep-dives): how individual Kali tools work, covering origin, internals, failure modes and the assumptions they rely on
- [bandit-practice](https://github.com/kazeemabubakri20255-prog/bandit-practice): OverTheWire Bandit, levels 0–34, written up as methods rather than answers
- [cybersecurity-audit-kazeemabubakri](https://github.com/kazeemabubakri20255-prog/cybersecurity-audit-kazeemabubakri): a first security audit of my own laptop, with checklist, findings and recommendations

---

#### Technical stack

Used in published work:

- **Security testing:** Burp Suite, sqlmap, Nmap, Metasploit Framework, MobSF, Wireshark, GoPhish
- **Languages:** Python, TypeScript, Bash, JavaScript, HTML/CSS, SQL
- **Backend and web:** FastAPI, PostgreSQL, Celery, Next.js, Docker Compose
- **Engineering:** pytest, Ruff, GitHub Actions, Git
- **Environments:** Kali Linux, Oracle VirtualBox (host-only lab networks), Docker, Termux on Android

---

#### Current learning

- **Bug bounty hunting** on HackerOne, started December 2026: reading program scope with [scope-check](https://github.com/kazeemabubakri20255-prog/scope-check) before testing anything
- **API security testing** against purpose-built labs — [VAmPI done](https://github.com/kazeemabubakri20255-prog/vampi-api-security-lab), crAPI next
- **Detection and security operations**: reading what attacks leave in logs, the defender's side of the lab work above
- **C** and **data structures and algorithms**
- **ISC2 Certified in Cybersecurity (CC)**, in progress

---

#### Notes and write-ups

<!--
  Add new entries at the top. One line each:
  - YYYY-MM · [Title](url) · what it covers in one clause
-->

- 2026-10 · [Linux post-exploitation report (PDF)](https://github.com/kazeemabubakri20255-prog/post-exploit/blob/main/linux-post-exploitation-report/report/Linux_Post-Exploitation_Practical_Report.pdf) · privilege and persistence review after root access
- 2026-09 · [Juice Shop and DVWA assessment](https://github.com/kazeemabubakri20255-prog/owasp-juice/blob/main/REPORT.md) · SQLi, XSS, IDOR, broken access control, RCE
- 2026-09 · [Metasploitable 2 penetration test](https://github.com/kazeemabubakri20255-prog/metasploitable2-pentest-report) · 15 findings, PTES structure
- 2026-09 · [DVWA: SQL injection, Low to Impossible](https://github.com/kazeemabubakri20255-prog/dvwa-practice/blob/main/05-sql-injection.md) · how each defence fails, and the one that holds
- 2026-09 · [Network traffic flow analysis](https://github.com/kazeemabubakri20255-prog/wireshark) · DNS → TCP → HTTP → TLS 1.3

---

#### Recognition

Winner, FORTIFY 2026 Security Challenge, NITHUB Cybersecurity Community, University of Lagos (December 2026)

---

#### Contact

[Portfolio](https://kazeem-abubakri.netlify.app) · [LinkedIn](https://www.linkedin.com/in/kazeem-abubakri-9b8209386) · [GitHub](https://github.com/kazeemabubakri20255-prog)
