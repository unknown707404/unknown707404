<img src="assets/header.svg" width="100%" alt="Terminal: whoami 0mr.ix. Focus: appsec, PCI DSS code review, servers and databases.">

Security-focused developer. I assess and fix live payment systems, run the servers and databases behind them, and build my own security tools. Six years in, open to AppSec, infosec and SOC roles.

<img src="assets/divider.svg" width="100%" alt="">

## Admin, data and security work

In 2026 I spent a six-month placement in the IT department of a multi-campus college, with admin access to the production systems. What I did there:

- Ran the Linux servers behind the student management system and fixed production outages. One was Tomcat running out of file descriptors, one was a hung HTTPS connector, and one kept coming back until I traced it to the VM's dynamic memory starving the Java heap.
- Looked after the live MySQL database: 30+ record correction cases, always backup first, change, verify, then a written report with a rollback step.
- Moved the databases of all five campuses (about 350 GB) into one source for the new system: export, transform, consolidate, import, reconcile, hand over.
- Took part in the quarterly PCI DSS v4.0.1 assessment. Manual code review of four ColdFusion apps, tracing untrusted input to the database, with CVSS and CWE on every finding.
- Did a full white-box review of the payment app (18 source files), wrote the findings register and the fix plan, then fixed things in production: removed debug hooks that exposed merchant keys, hardened the error handler, secured session cookies, stopped log injection.
- Built a tool that pulls marks from the system's API and fills the official outcome-attainment Excel workbooks automatically, one per subject. It used to be done by hand. Python first, then rebuilt in ColdFusion with a login, run history and scheduling.

<img src="assets/divider.svg" width="100%" alt="">

## Projects

Most of my repos are private, so here's what's in them. Happy to show the code if you ask.

<table>
<tr>
<td width="60%" valign="top">

**Vaultly** <sub>2026, not on GitHub yet</sub>

A password manager where the server never sees your passwords. Everything is encrypted in the browser with AES-GCM-256 before it leaves, keys come from PBKDF2, and there's TOTP 2FA on top. Runs as a web app, a Chrome extension and a desktop app with a tray icon, all on the same backend. I test it with Puppeteer, including long soak runs.

<sub>JavaScript, Web Crypto API, FastAPI, SQLite</sub>

</td>
<td width="40%" align="center"><img src="assets/vaultly.png" width="300" alt="Vaultly"></td>
</tr>
<tr>
<td width="60%" valign="top">

**Road Intelligence** <sub>2026, private</sub>

Navigation app for iPhone, built for Malaysia and Egypt first. I wrote the navigation core myself in Swift (map matching, routing, lane guidance) and it has 150+ tests, including a GPS simulator that pushes it up to 480 km/h. The backend is FastAPI with PostGIS and doesn't store location history.

<sub>Swift, SwiftUI, MapLibre, FastAPI, PostGIS, Docker</sub>

</td>
<td width="40%" align="center"><img src="assets/road-intelligence.png" width="300" alt="Road Intelligence"></td>
</tr>
<tr>
<td width="60%" valign="top">

**MSC OFF** <sub>2026, private</sub>

Offline music player for iPhone. It can recognise a song from the mic in about four seconds, shows lyrics that follow the track, and works from the lock screen and Control Center.

<sub>Swift, SwiftUI, SwiftData, AVFoundation</sub>

</td>
<td width="40%" align="center"><img src="assets/msc-off.png" width="300" alt="MSC OFF"></td>
</tr>
<tr>
<td width="60%" valign="top">

**Translator AI** <sub>2026, private, live on Firefox Add-ons</sub>

Select text on any page and get the translation right there. 100+ languages, several providers with fallback when one fails, and voices that match the dialect. No analytics.

<sub>JavaScript, Manifest V3, IndexedDB</sub>

</td>
<td width="40%" align="center"><img src="assets/translator-ai.png" width="300" alt="Translator AI"></td>
</tr>
<tr>
<td width="60%" valign="top">

**MindTrack** <sub>2026, private</sub>

Wellness app for students: check-ins, journal, habits, and a chat. The journal is encrypted on the phone before it's saved. Messages that look like a crisis never reach the AI model, they go straight to the support screen.

<sub>Flutter, Firebase, FastAPI, Gemini API</sub>

</td>
<td width="40%" align="center"><img src="assets/mindtrack.svg" width="300" alt="MindTrack"></td>
</tr>
<tr>
<td width="60%" valign="top">

**[Islamic Tasbeeh Reminder](https://github.com/unknown707404/Islamic-tasbeh-reminder)** <sub>started 2024</sub>

Dhikr reminders with audio, prayer times with azan for 190+ countries, Azkar and Ramadan mode. Same code runs on Chrome and Firefox. The background is a WebGL shader I wrote without any library.

<sub>JavaScript, Manifest V3, WebGL</sub>

</td>
<td width="40%" align="center"><img src="https://raw.githubusercontent.com/unknown707404/Islamic-tasbeh-reminder/main/docs/popup-dhikr.png" width="210" alt="Islamic Tasbeeh Reminder"></td>
</tr>
<tr>
<td width="60%" valign="top">

**[Anghami Ad Blocker](https://github.com/unknown707404/anghami-ad-blocker)** <sub>2026</sub>

Blocks ads on the Anghami web player. It stops the requests at network level, hides what's left with CSS, and closes ad popups through the player's own button so the music doesn't get stuck.

<sub>JavaScript, declarativeNetRequest</sub>

</td>
<td width="40%" align="center"><img src="https://raw.githubusercontent.com/unknown707404/anghami-ad-blocker/main/docs/popup.png" width="200" alt="Anghami Ad Blocker"></td>
</tr>
<tr>
<td width="60%" valign="top">

**WiFi Guardian** <sub>2025, private</sub>

Dashboard for checking how secure a home Wi-Fi network is, with advice on what to fix. Still a prototype, the scan data is simulated for now.

<sub>TypeScript, React, Supabase</sub>

</td>
<td width="40%" align="center"><img src="assets/wifi-guardian.png" width="300" alt="WiFi Guardian"></td>
</tr>
</table>

Other things I've built: a WiFi security checker in Python with Scapy and Nmap (finds open/WEP networks, weak WPA setups, default router logins, possible rogue APs), a lost & found platform with JWT + bcrypt auth and AI matching in four languages, BookIt AI (YOLO + EasyOCR for pulling text out of scans), an Instagram follow reminder extension, and a couple of C++ and Java systems from when I started.

<img src="assets/divider.svg" width="100%" alt="">

## Security tools on my bench

Next up. Not released yet, repos coming as each one is ready.

| Tool | What it will do |
| --- | --- |
| `headscan` | Check a site's security headers, cookies and TLS setup, and grade what's missing |
| `logsentry` | Read auth and web server logs, flag brute force and injection attempts, tag them with MITRE ATT&CK techniques |
| `cfml-audit` | Static security checks for ColdFusion code, the kind of review I did by hand for PCI DSS |
| `portmap` | Nmap wrapper that turns a scan into a readable report with risky services called out |
| `phishcheck` | Pull apart a suspicious email: SPF, DKIM, DMARC, sender mismatch, link targets |
| `hashaudit` | Find weak, reused and breached passwords in a hash dump, for authorised audits |

<img src="assets/divider.svg" width="100%" alt="">

## By year

| | |
| --- | --- |
| 2026 | Road Intelligence, MSC OFF, Vaultly, Translator AI, MindTrack, Anghami Ad Blocker, Instagram Follow Reminder |
| 2025 | WiFi Security Checker, Lost & Found Platform, WiFi Guardian |
| 2024 | Islamic Tasbeeh Reminder, BookIt AI |
| 2023 | Majestic Cinema (C++), Slice City (Java) |

<img src="assets/divider.svg" width="100%" alt="">

## Security

What I've actually used in projects: AES-GCM-256, PBKDF2-SHA256, TOTP (RFC 6238), JWT and session tokens, bcrypt, rate limiting, CORS, defending against XSS / CSRF / SQL injection, Firestore rules and Postgres row-level security, strict CSP in extensions. From the assessment work: PCI DSS v4.0.1, secure code review, CVSS and CWE. On the network side: Scapy and Nmap for wireless auditing, and Docker container security.

What I've trained in:

- Penetration testing end to end: recon, scanning, exploitation, post-exploitation and reporting
- Ethical hacking of networks, web apps and client machines, and how to defend against each attack
- Attacking and hardening Docker containers
- Operating system and computer security fundamentals
- Advanced SQL, and parallel programming in Java

<img src="assets/divider.svg" width="100%" alt="">

## Stack

Languages: Python, TypeScript, JavaScript, Swift, Dart, C++, Java<br>
Web: React, Angular, Node/Express, FastAPI, Tailwind<br>
Mobile: SwiftUI, Flutter<br>
Data: PostgreSQL/PostGIS, MySQL, SQLite, Firebase, Supabase<br>
Admin and data: Linux servers, Tomcat, MySQL administration, backups and restores, data migration, Excel reporting automation, ColdFusion/Lucee<br>
Other: Docker, Git, Bash, Puppeteer, OpenCV, YOLO

<img src="assets/languages.svg" width="380" alt="languages in my public repos">

BSc Computer Science (Hons). I speak Arabic, English and some Malay.

<img src="assets/divider.svg" width="100%" alt="">

## Contact

<!-- add LinkedIn / email here -->
Open an issue on any repo and I'll get back to you.
