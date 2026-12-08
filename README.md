<div align="center">

<img src="assets/header.svg" width="100%" alt="0mr.ix. Full-stack developer, application security and cybersecurity.">

</div>

<br>

I'm a full-stack developer and cybersecurity practitioner with six years of experience. I build web applications, browser extensions, mobile apps and the APIs behind them, and I work on the security side of the same systems: application security, applied cryptography, authentication, and wireless network security.

My security work includes a zero-knowledge password manager, a Wi-Fi security checker, and secure-by-default engineering across every project: JWT authentication, bcrypt hashing, client-side encryption, and protection against XSS, CSRF and SQL injection. It is backed by hands-on training in ethical hacking, penetration testing and Docker container security.

<br>

## What I do

<table>
<tr>
<td colspan="2" valign="top">

**Cybersecurity and application security**<br>
Applied cryptography (AES-GCM-256, PBKDF2-SHA256, key derivation and domain separation), TOTP two-factor authentication (RFC 6238), JWT and session-token authentication, bcrypt, web application security (XSS, CSRF and SQL injection prevention), CORS, rate limiting, wireless network security, Docker container security, and ethical hacking and penetration testing fundamentals.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**Browser extensions**<br>
Manifest V3 on Chrome, Edge and Firefox. Service workers, content scripts in isolated and page worlds, declarativeNetRequest, offscreen documents, alarms and notifications, Shadow DOM interfaces.

</td>
<td width="50%" valign="top">

**Web front end**<br>
JavaScript and TypeScript, React, Vite, Tailwind CSS, component systems, installable PWAs, and hand-written WebGL shaders where an interface calls for it.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**Mobile**<br>
Native iOS in Swift and SwiftUI with SwiftData, AVFoundation, ActivityKit and MapLibre. Flutter and Dart with Firebase Authentication and Firestore, local notifications, secure storage and localisation. Capacitor for shipping web apps to iOS and Android.

</td>
<td width="50%" valign="top">

**Back end and AI integration**<br>
Python with FastAPI, SQLAlchemy and PostgreSQL/PostGIS, migrations with Alembic, containerised with Docker, tested with pytest. LLM features built on the Gemini and OpenAI APIs, with model fallback and safety checks that run before any model call.

</td>
</tr>
</table>

## Security in practice

| Area | What I built | Project |
| --- | --- | --- |
| **Zero-knowledge design** | Password manager where all encryption happens in the client; the server stores only ciphertext and never sees the master password or vault contents | Vaultly |
| **Applied cryptography** | AES-GCM-256 encryption, PBKDF2-SHA256 key derivation and TOTP two-factor authentication, with expiring session tokens | Vaultly |
| **Authentication and web defences** | JWT with 24-hour expiry, bcrypt password hashing, rate limiting, and protection against CSRF, XSS and SQL injection | Lost & Found Platform |
| **Wireless security assessment** | Command-line scanner that flags open and WEP networks, outdated WPA/WPA2 settings, default router credentials and possible rogue access points, then writes a scored report with fixes | WiFi Security Checker |
| **Network filtering** | Declarative request-blocking rules that stop traffic before it leaves the browser, backed by DOM-level cleanup | Anghami Ad Blocker |
| **Encryption at rest** | Journal entries encrypted on the device with AES-256; the key stays in platform secure storage and the database only receives ciphertext and IV | MindTrack |
| **Access control** | Firestore rules that keep user data owner-only and reserve moderation actions for moderators; Postgres row-level security on every user table | MindTrack, WiFi Guardian |
| **API security** | Token authentication, rate limiting, secrets only from environment variables, and no location history stored; upstream keys stay on the server behind a proxy | Road Intelligence |
| **Hardened extensions** | Manifest V3, `script-src 'self'` content security policy, no remote code, and host permissions limited to the APIs each feature needs | Islamic Tasbeeh Reminder, Translator AI |
| **Isolation** | In-page UI rendered inside a Shadow DOM, and page-world scripts kept to the minimum that must run there | Translator AI, Anghami Ad Blocker |
| **AI safety** | Crisis keyword screening on device and server before any model call, with a test that keeps both lists identical | MindTrack |
| **Network security tooling** | Prototype dashboard for assessing home Wi-Fi risk, devices and channel congestion | WiFi Guardian |

## Featured projects

Security work first, then most recent. Private and unpublished projects are available to walk through on request.

<table>
<tr>
<td width="58%" valign="top">

### Vaultly – Password Security Manager

![Source on request](https://img.shields.io/badge/source_on_request-161b22?style=flat-square&logo=github&logoColor=8b949e) ![2026](https://img.shields.io/badge/2026-161b22?style=flat-square)

Zero-knowledge password manager delivered as a web app, a Chrome extension and a desktop app, all sharing one backend.

- All encryption happens client-side; the server only ever stores encrypted data
- Strong key derivation, AES-GCM-256 encryption and TOTP two-factor authentication, with session-based login and expiring tokens
- Desktop app with a system tray icon and global hotkey
- Built to fail safely feature by feature, and covered by automated headless, performance and soak tests with Puppeteer

`JavaScript` `Web Crypto API` `Python` `FastAPI` `SQLite` `Manifest V3` `Puppeteer`

</td>
<td width="42%" align="center" valign="middle">

<img src="assets/vaultly.png" width="330" alt="Vaultly">

</td>
</tr>
<tr>
<td width="58%" valign="top">

### Road Intelligence

![Private](https://img.shields.io/badge/private-161b22?style=flat-square&logo=github&logoColor=8b949e) ![December 2026](https://img.shields.io/badge/December_2026-161b22?style=flat-square)

iPhone navigation app for Malaysia and Egypt, with its own navigation core and a FastAPI and PostGIS backend.

- Pure-Swift navigation core: location validation, map matching, routing, lane guidance and a GPS simulator, covered by more than 150 unit tests
- Stress-tested in simulation from 0 to 480 km/h, including tunnels, GPS spikes and out-of-order fixes
- Speed-camera and toll alerts, offline map areas, and saved routes that work without a connection
- Backend with token authentication, rate limiting, provenance on every data item, and no stored location history; more than 200 tests

`Swift` `SwiftUI` `MapLibre` `Python` `FastAPI` `PostGIS` `Docker`

</td>
<td width="42%" align="center" valign="middle">

<img src="assets/road-intelligence.png" width="330" alt="Road Intelligence">

</td>
</tr>
<tr>
<td width="58%" valign="top">

### MSC OFF

![Private](https://img.shields.io/badge/private-161b22?style=flat-square&logo=github&logoColor=8b949e) ![December 2026](https://img.shields.io/badge/December_2026-161b22?style=flat-square)

Offline music player for iPhone with song recognition, synced lyrics and system-wide playback controls.

- Library, playlists and downloads persisted with SwiftData
- Song recognition from the microphone, answered in about four seconds for a clear song
- Lyrics page that follows the track, with support for your own lyrics
- Lock-screen and Control Center controls, Live Activities and an App Intent for recognition

`Swift` `SwiftUI` `SwiftData` `AVFoundation` `ActivityKit` `App Intents` `WidgetKit`

</td>
<td width="42%" align="center" valign="middle">

<img src="assets/msc-off.png" width="330" alt="MSC OFF">

</td>
</tr>
<tr>
<td width="58%" valign="top">

### Translator AI

![Private](https://img.shields.io/badge/private-161b22?style=flat-square&logo=github&logoColor=8b949e) ![November 2026](https://img.shields.io/badge/November_2026-161b22?style=flat-square)

Browser extension that translates any selected text in place, with dialect-aware speech, in more than 100 languages.

- Published on Firefox Add-ons under the MIT licence
- Multiple translation providers with automatic fallback
- In-page popup isolated in a Shadow DOM so host-page styles cannot break it
- IndexedDB cache with expiry, history and pinned translations
- No analytics or telemetry; text only goes to the provider the user chose

`JavaScript` `Manifest V3` `IndexedDB` `Shadow DOM` `Web Speech`

</td>
<td width="42%" align="center" valign="middle">

<img src="assets/translator-ai.png" width="330" alt="Translator AI">

</td>
</tr>
<tr>
<td width="58%" valign="top">

### MindTrack

![Private](https://img.shields.io/badge/private-161b22?style=flat-square&logo=github&logoColor=8b949e) ![November 2026](https://img.shields.io/badge/November_2026-161b22?style=flat-square)

Student wellness app with check-ins, an encrypted journal, habits, a moderated community and a supportive chat.

- Journal encrypted on the device with AES-256 before it reaches the database
- Firestore security rules for owner-only data and moderator-only actions
- Crisis messages are escalated before any model is called, and never sent to it
- Gemini model fallback, pytest and Flutter test suites, English and Malay

`Flutter` `Dart` `Firebase` `Python` `FastAPI` `Gemini API`

</td>
<td width="42%" align="center" valign="middle">

<img src="assets/mindtrack.svg" width="330" alt="MindTrack">

</td>
</tr>
<tr>
<td width="58%" valign="top">

### [Islamic Tasbeeh Reminder](https://github.com/unknown707404/Islamic-tasbeh-reminder)

![Public](https://img.shields.io/badge/public-161b22?style=flat-square&logo=github&logoColor=3fb950) ![September 2026](https://img.shields.io/badge/September_2026-161b22?style=flat-square)

Cross-browser extension for dhikr reminders with Arabic audio, location-aware prayer times with azan, daily Azkar, and Jumu'ah and Ramadan reminders.

- Prayer times for more than 190 countries, with automatic location detection
- One source tree packaged for the Chrome Web Store and Firefox Add-ons
- A compatibility shim that presents Firefox's promise-based `browser.*` API as dual-mode `chrome.*`
- Audio played through an offscreen document on Chromium, where the service worker has no DOM
- Strict content security policy and an animated background in raw WebGL

`JavaScript` `Manifest V3` `WebGL` `Bash`

</td>
<td width="42%" align="center" valign="middle">

<a href="https://github.com/unknown707404/Islamic-tasbeh-reminder"><img src="https://raw.githubusercontent.com/unknown707404/Islamic-tasbeh-reminder/main/docs/popup-dhikr.png" width="240" alt="Islamic Tasbeeh Reminder"></a>

</td>
</tr>
<tr>
<td width="58%" valign="top">

### [Anghami Ad Blocker](https://github.com/unknown707404/anghami-ad-blocker)

![Public](https://img.shields.io/badge/public-161b22?style=flat-square&logo=github&logoColor=3fb950) ![April 2026](https://img.shields.io/badge/April_2026-161b22?style=flat-square)

Single-site content blocker for a music streaming web player that works in three layers: network rules, pre-paint CSS and DOM cleanup.

- Static declarativeNetRequest rules block requests before they are sent
- Ads are dismissed through the player's own controls so playback never stalls
- A page-world patch reports unsupported codecs so the player falls back to a stream Firefox on Linux can decode
- One manifest for Chromium and Firefox, no build step, no dependencies

`JavaScript` `Manifest V3` `declarativeNetRequest`

</td>
<td width="42%" align="center" valign="middle">

<a href="https://github.com/unknown707404/anghami-ad-blocker"><img src="https://raw.githubusercontent.com/unknown707404/anghami-ad-blocker/main/docs/popup.png" width="220" alt="Anghami Ad Blocker"></a>

</td>
</tr>
<tr>
<td width="58%" valign="top">

### WiFi Guardian

![Private](https://img.shields.io/badge/private-161b22?style=flat-square&logo=github&logoColor=8b949e) ![December 2025](https://img.shields.io/badge/December_2025-161b22?style=flat-square)

Prototype of an installable dashboard for reviewing home Wi-Fi security, with AI-written insights and step-by-step fix plans.

- Risk scoring, scan history and per-scan reports
- Device inventory with remediation steps, and channel congestion analysis
- Postgres row-level security on every user table
- Scan input is simulated in this prototype

`TypeScript` `React` `Vite` `Tailwind CSS` `Supabase` `Capacitor`

</td>
<td width="42%" align="center" valign="middle">

<img src="assets/wifi-guardian.png" width="330" alt="WiFi Guardian">

</td>
</tr>
</table>

### More projects

| Project | What it is | Stack |
| --- | --- | --- |
| **WiFi Security Checker** | Command-line tool that scans nearby wireless networks, flags security weaknesses and generates a plain-language report with a score and specific fixes for each network. Unpublished. | Python, Scapy, Nmap |
| **Lost & Found Platform** | Full-stack multilingual platform with a JWT and bcrypt authentication layer, AI matching of lost and found reports by description and image similarity, and a validated file upload pipeline. English, Malay, Arabic and Chinese. | React 18, TypeScript, FastAPI, PostgreSQL, i18next, Tailwind CSS |
| **BookIt AI** | Document processing app that combines YOLO 11x segmentation with EasyOCR to extract text from scans, with OpenCV and Pillow preprocessing for low-quality images. | Angular 19, TypeScript, FastAPI, YOLO 11x, EasyOCR, OpenCV |
| **Instagram Follow Reminder** | Browser extension that tracks follow activity and reminds the user about it. | JavaScript, Manifest V3 |
| **Majestic Cinema and Slice City** | A cinema booking system in C++ and a pizza ordering system in Java using the Strategy and Factory patterns. | C++, Java |

## Project timeline

| Year | Projects |
| --- | --- |
| **2026** | **Road Intelligence** – iOS navigation app and API<br>**MSC OFF** – iOS music player<br>**Vaultly** – zero-knowledge password manager<br>**Translator AI** – browser extension<br>**MindTrack** – mobile app and API<br>**Anghami Ad Blocker** – browser extension<br>**Instagram Follow Reminder** – browser extension |
| **2025** | **WiFi Security Checker** – security tool<br>**Lost & Found Platform** – full-stack web platform<br>**WiFi Guardian** – web dashboard prototype |
| **2024** | **Islamic Tasbeeh Reminder** – browser extension, published here at v1.6.0 in 2026<br>**BookIt AI** – document processing app |
| **2023** | **Majestic Cinema** – C++ booking system<br>**Slice City** – Java ordering system |

## Technology

**Security**

![AES-GCM-256](https://img.shields.io/badge/AES--GCM--256-161b22?style=flat-square)
![PBKDF2](https://img.shields.io/badge/PBKDF2--SHA256-161b22?style=flat-square)
![TOTP](https://img.shields.io/badge/TOTP_2FA-161b22?style=flat-square)
![JWT](https://img.shields.io/badge/JWT-161b22?style=flat-square&logo=jsonwebtokens&logoColor=e6edf3)
![bcrypt](https://img.shields.io/badge/bcrypt-161b22?style=flat-square)
![Web Crypto API](https://img.shields.io/badge/Web_Crypto_API-161b22?style=flat-square)
![Nmap](https://img.shields.io/badge/Nmap-161b22?style=flat-square)
![Scapy](https://img.shields.io/badge/Scapy-161b22?style=flat-square)
![Docker security](https://img.shields.io/badge/Docker_security-161b22?style=flat-square&logo=docker&logoColor=2496ed)
![OWASP](https://img.shields.io/badge/XSS_·_CSRF_·_SQLi_prevention-161b22?style=flat-square&logo=owasp&logoColor=e6edf3)

**Languages**

![JavaScript](https://img.shields.io/badge/JavaScript-161b22?style=flat-square&logo=javascript&logoColor=f7df1e)
![TypeScript](https://img.shields.io/badge/TypeScript-161b22?style=flat-square&logo=typescript&logoColor=3178c6)
![Swift](https://img.shields.io/badge/Swift-161b22?style=flat-square&logo=swift&logoColor=f05138)
![Python](https://img.shields.io/badge/Python-161b22?style=flat-square&logo=python&logoColor=4b8bbe)
![Dart](https://img.shields.io/badge/Dart-161b22?style=flat-square&logo=dart&logoColor=40c4ff)
![C++](https://img.shields.io/badge/C%2B%2B-161b22?style=flat-square&logo=cplusplus&logoColor=659ad2)
![Java](https://img.shields.io/badge/Java-161b22?style=flat-square&logo=openjdk&logoColor=e6edf3)
![HTML5](https://img.shields.io/badge/HTML5-161b22?style=flat-square&logo=html5&logoColor=e34f26)
![CSS](https://img.shields.io/badge/CSS-161b22?style=flat-square&logo=css&logoColor=a074c4)
![Bash](https://img.shields.io/badge/Bash-161b22?style=flat-square&logo=gnubash&logoColor=89e051)

**Front end and extensions**

![React](https://img.shields.io/badge/React-161b22?style=flat-square&logo=react&logoColor=61dafb)
![Angular](https://img.shields.io/badge/Angular-161b22?style=flat-square&logo=angular&logoColor=dd0031)
![Vite](https://img.shields.io/badge/Vite-161b22?style=flat-square&logo=vite&logoColor=9f7aea)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-161b22?style=flat-square&logo=tailwindcss&logoColor=38bdf8)
![WebGL](https://img.shields.io/badge/WebGL-161b22?style=flat-square&logo=webgl&logoColor=e6edf3)
![PWA](https://img.shields.io/badge/PWA-161b22?style=flat-square&logo=pwa&logoColor=a78bfa)
![Chrome Extensions](https://img.shields.io/badge/Chrome_Extensions_MV3-161b22?style=flat-square&logo=googlechrome&logoColor=e6edf3)
![Firefox Add-ons](https://img.shields.io/badge/Firefox_Add--ons-161b22?style=flat-square&logo=firefoxbrowser&logoColor=ff9500)

**Mobile**

![iOS](https://img.shields.io/badge/iOS_SwiftUI-161b22?style=flat-square&logo=apple&logoColor=e6edf3)
![Flutter](https://img.shields.io/badge/Flutter-161b22?style=flat-square&logo=flutter&logoColor=54c5f8)
![Capacitor](https://img.shields.io/badge/Capacitor-161b22?style=flat-square&logo=capacitor&logoColor=53b9ff)
![Android](https://img.shields.io/badge/Android-161b22?style=flat-square&logo=android&logoColor=3ddc84)

**Back end, data and AI**

![FastAPI](https://img.shields.io/badge/FastAPI-161b22?style=flat-square&logo=fastapi&logoColor=2bbc8a)
![Node.js](https://img.shields.io/badge/Node.js-161b22?style=flat-square&logo=nodedotjs&logoColor=5fa04e)
![Express](https://img.shields.io/badge/Express-161b22?style=flat-square&logo=express&logoColor=e6edf3)
![MySQL](https://img.shields.io/badge/MySQL-161b22?style=flat-square&logo=mysql&logoColor=6c9bd2)
![SQLite](https://img.shields.io/badge/SQLite-161b22?style=flat-square&logo=sqlite&logoColor=6c9bd2)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-161b22?style=flat-square&logo=sqlalchemy&logoColor=d71f00)
![OpenCV](https://img.shields.io/badge/OpenCV-161b22?style=flat-square&logo=opencv&logoColor=5c3ee8)
![YOLO](https://img.shields.io/badge/YOLO_11x-161b22?style=flat-square&logo=yolo&logoColor=e6edf3)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL_PostGIS-161b22?style=flat-square&logo=postgresql&logoColor=6c9bd2)
![Docker](https://img.shields.io/badge/Docker-161b22?style=flat-square&logo=docker&logoColor=2496ed)
![Firebase](https://img.shields.io/badge/Firebase-161b22?style=flat-square&logo=firebase&logoColor=ffca28)
![Supabase](https://img.shields.io/badge/Supabase-161b22?style=flat-square&logo=supabase&logoColor=3ecf8e)
![Gemini API](https://img.shields.io/badge/Gemini_API-161b22?style=flat-square&logo=googlegemini&logoColor=8e9cf5)
![Pytest](https://img.shields.io/badge/pytest-161b22?style=flat-square&logo=pytest&logoColor=58a6ff)

**Tooling**

![Git](https://img.shields.io/badge/Git-161b22?style=flat-square&logo=git&logoColor=f05032)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-161b22?style=flat-square&logo=githubactions&logoColor=58a6ff)
![Linux](https://img.shields.io/badge/Linux-161b22?style=flat-square&logo=linux&logoColor=e6edf3)
![Puppeteer](https://img.shields.io/badge/Puppeteer-161b22?style=flat-square&logo=puppeteer&logoColor=40b5a4)
![ESLint](https://img.shields.io/badge/ESLint-161b22?style=flat-square&logo=eslint&logoColor=8080f2)

## Certifications and training

**Cybersecurity**

- Offensive Hacking Unfolded: Become a Pro Pentester – Coursera
- Learn Ethical Hacking From Scratch – Udemy
- The Beginner's Guide to Practical Cyber Hacking Skills – Udemy
- Hacking and Securing Docker Containers v2.0 – Udemy
- Introduction to Computers, Operating Systems and Security – Coursera
- Cybersecurity Awareness: Cybersecurity Terminology – LinkedIn Learning

**Software and data**

- Advanced SQL Guide, Certificate of Completion – Udemy
- Parallel Programming in Java – Coursera

**Education**

- Bachelor of Computer Science (Honours)

**Languages**

- Arabic (native), English (fluent), Malay (conversational)

## How I work

- **Ship the whole thing.** The extensions here are complete products: interface, background logic, packaging and store-ready builds.
- **Fewer moving parts.** I reach for the platform first. Both public extensions run with no framework, no bundler and no runtime dependencies.
- **Cross-browser by design.** One source tree, with differences isolated in a thin compatibility layer and per-browser manifests.
- **Privacy as a default.** No analytics and no tracking. Data stays in local storage unless a feature needs a network call.
- **Document the reasoning.** READMEs explain the architecture and the trade-offs, so the next person can change the code safely.

## GitHub

<div align="center">

<img src="assets/languages.svg" width="420" alt="Language breakdown across public repositories">

</div>

<sub>Generated from live GitHub data by <a href="scripts/build_cards.py">a small script in this repository</a> and refreshed weekly by GitHub Actions.</sub>

## Contact

<!-- Add further links here, for example LinkedIn, a portfolio site or a public email address. -->

[![GitHub](https://img.shields.io/badge/GitHub-unknown707404-161b22?style=flat-square&logo=github&logoColor=e6edf3)](https://github.com/unknown707404)

I'm open to roles that combine software development with security, such as security-focused developer, information security analyst or SOC analyst positions, and to freelance work. The quickest way to reach me is to open an issue on any of my repositories.
