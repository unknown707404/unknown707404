<div align="center">

<img src="assets/header.svg" width="100%" alt="0mr.ix, software developer. Six years building for the browser, the web and mobile.">

</div>

<br>

I'm a software developer with six years of experience and a security-first approach to engineering. I work across the stack: browser extensions, web applications, mobile apps and the API backends behind them, and I build products end to end on my own, from architecture through to packaging and store submission.

Security runs through the work here: network-level request filtering, on-device encryption, database access rules, least-privilege permissions and strict content security policies.

<br>

## What I do

<table>
<tr>
<td colspan="2" valign="top">

**Security engineering**<br>
Network-layer request filtering, client-side encryption with keys held in device secure storage, row-level and document-level access rules, least-privilege extension permissions, strict content security policies with no remote code, and safety screening in front of LLM features.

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
Flutter and Dart with Firebase Authentication and Firestore, local notifications, secure storage and localisation. Capacitor for shipping web apps to iOS and Android.

</td>
<td width="50%" valign="top">

**Back end and AI integration**<br>
Python with FastAPI and Pydantic, tested with pytest. LLM features built on the Gemini and OpenAI APIs, with model fallback and safety checks that run before any model call.

</td>
</tr>
</table>

## Security in practice

| Area | What I built | Project |
| --- | --- | --- |
| **Network filtering** | Declarative request-blocking rules that stop traffic before it leaves the browser, backed by DOM-level cleanup | Anghami Ad Blocker |
| **Encryption at rest** | Journal entries encrypted on the device with AES-256; the key stays in platform secure storage and the database only receives ciphertext and IV | MindTrack |
| **Access control** | Firestore rules that keep user data owner-only and reserve moderation actions for moderators; Postgres row-level security on every user table | MindTrack, WiFi Guardian |
| **Hardened extensions** | Manifest V3, `script-src 'self'` content security policy, no remote code, and host permissions limited to the APIs each feature needs | Islamic Tasbeeh Reminder, Translator AI |
| **Isolation** | In-page UI rendered inside a Shadow DOM, and page-world scripts kept to the minimum that must run there | Translator AI, Anghami Ad Blocker |
| **AI safety** | Crisis keyword screening on device and server before any model call, with a test that keeps both lists identical | MindTrack |
| **Network security tooling** | Prototype dashboard for assessing home Wi-Fi risk, devices and channel congestion | WiFi Guardian |

## Featured projects

Most recent first. Private repositories are available to walk through on request.

<table>
<tr>
<td width="58%" valign="top">

### Translator AI

![Private](https://img.shields.io/badge/private-161b22?style=flat-square&logo=github&logoColor=8b949e) ![November 2026](https://img.shields.io/badge/November_2026-161b22?style=flat-square)

Browser extension that translates any selected text in place, with dialect-aware speech, in more than 100 languages.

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

## Project timeline

| Year | Project | Type |
| --- | --- | --- |
| **2026** | **Translator AI** – November<br>**MindTrack** – November<br>**Islamic Tasbeeh Reminder** – September, v1.6.0<br>**Anghami Ad Blocker** – April, updated to v1.2.3 in September | Browser extension<br>Mobile app and API<br>Browser extension<br>Browser extension |
| **2025** | **WiFi Guardian** – December | Web app, PWA |
| **2023 – 2024** | Joined GitHub in December 2023. Work from this period is not hosted on this account. | |

## Technology

**Languages**

![JavaScript](https://img.shields.io/badge/JavaScript-161b22?style=flat-square&logo=javascript&logoColor=f7df1e)
![TypeScript](https://img.shields.io/badge/TypeScript-161b22?style=flat-square&logo=typescript&logoColor=3178c6)
![Python](https://img.shields.io/badge/Python-161b22?style=flat-square&logo=python&logoColor=4b8bbe)
![Dart](https://img.shields.io/badge/Dart-161b22?style=flat-square&logo=dart&logoColor=40c4ff)
![HTML5](https://img.shields.io/badge/HTML5-161b22?style=flat-square&logo=html5&logoColor=e34f26)
![CSS](https://img.shields.io/badge/CSS-161b22?style=flat-square&logo=css&logoColor=a074c4)
![Bash](https://img.shields.io/badge/Bash-161b22?style=flat-square&logo=gnubash&logoColor=89e051)

**Front end and extensions**

![React](https://img.shields.io/badge/React-161b22?style=flat-square&logo=react&logoColor=61dafb)
![Vite](https://img.shields.io/badge/Vite-161b22?style=flat-square&logo=vite&logoColor=9f7aea)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-161b22?style=flat-square&logo=tailwindcss&logoColor=38bdf8)
![WebGL](https://img.shields.io/badge/WebGL-161b22?style=flat-square&logo=webgl&logoColor=e6edf3)
![PWA](https://img.shields.io/badge/PWA-161b22?style=flat-square&logo=pwa&logoColor=a78bfa)
![Chrome Extensions](https://img.shields.io/badge/Chrome_Extensions_MV3-161b22?style=flat-square&logo=googlechrome&logoColor=e6edf3)
![Firefox Add-ons](https://img.shields.io/badge/Firefox_Add--ons-161b22?style=flat-square&logo=firefoxbrowser&logoColor=ff9500)

**Mobile**

![Flutter](https://img.shields.io/badge/Flutter-161b22?style=flat-square&logo=flutter&logoColor=54c5f8)
![Capacitor](https://img.shields.io/badge/Capacitor-161b22?style=flat-square&logo=capacitor&logoColor=53b9ff)
![Android](https://img.shields.io/badge/Android-161b22?style=flat-square&logo=android&logoColor=3ddc84)

**Back end, data and AI**

![FastAPI](https://img.shields.io/badge/FastAPI-161b22?style=flat-square&logo=fastapi&logoColor=2bbc8a)
![Firebase](https://img.shields.io/badge/Firebase-161b22?style=flat-square&logo=firebase&logoColor=ffca28)
![Supabase](https://img.shields.io/badge/Supabase-161b22?style=flat-square&logo=supabase&logoColor=3ecf8e)
![Gemini API](https://img.shields.io/badge/Gemini_API-161b22?style=flat-square&logo=googlegemini&logoColor=8e9cf5)
![Pytest](https://img.shields.io/badge/pytest-161b22?style=flat-square&logo=pytest&logoColor=58a6ff)

**Tooling**

![Git](https://img.shields.io/badge/Git-161b22?style=flat-square&logo=git&logoColor=f05032)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-161b22?style=flat-square&logo=githubactions&logoColor=58a6ff)
![Linux](https://img.shields.io/badge/Linux-161b22?style=flat-square&logo=linux&logoColor=e6edf3)
![ESLint](https://img.shields.io/badge/ESLint-161b22?style=flat-square&logo=eslint&logoColor=8080f2)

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

I'm open to freelance and full-time work. The quickest way to reach me is to open an issue on any of my repositories.
