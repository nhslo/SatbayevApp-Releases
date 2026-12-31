<p align="center">
  <img src="assets/appsatbayev-mark.png" width="128" alt="AppSatbayev application icon" />
</p>

<h1 align="center">AppSatbayev</h1>

<p align="center">
  Student companion for Satbayev University on Android.
</p>

> **Independent project:** AppSatbayev is an unofficial application. It is not
> an official product of Satbayev University and does not claim its approval,
> sponsorship or affiliation. University names identify the educational context;
> academic records and third-party services remain subject to their owners' rights
> and terms. Verify important academic information through official channels.

<p align="center">
  <a href="https://github.com/nhslo/SatbayevApp-Releases/releases/latest"><img src="https://img.shields.io/github/v/release/nhslo/SatbayevApp-Releases?label=Stable&color=00796B&style=flat-square" alt="Latest stable release" /></a>
  <a href="https://github.com/nhslo/SatbayevApp-Releases/actions"><img src="https://img.shields.io/badge/Build-GitHub%20Actions-24292F?style=flat-square&logo=githubactions" alt="Built by GitHub Actions" /></a>
  <img src="https://img.shields.io/badge/Android-7.0%2B-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android 7.0 or newer" />
  <a href="https://github.com/nhslo/SatbayevApp-Releases/releases"><img src="https://img.shields.io/badge/Releases-history-4A6FA5?style=flat-square" alt="Release history" /></a>
  <a href="https://youtu.be/YvSU7m5kXR4"><img src="https://img.shields.io/badge/YouTube-Watch-FF0000?style=flat-square&logo=youtube&logoColor=white" alt="Watch on YouTube" /></a>
</p>

---

<h2 align="center">See it in action <a href="https://youtu.be/YvSU7m5kXR4"><img src="assets/youtube.svg" height="22" alt="Watch on YouTube" /></a></h2>

<p align="center">
  <a href="https://youtu.be/YvSU7m5kXR4"><img src="media/preview.webp" width="100%" alt="Short preview of the Satbayev App film" /></a>
</p>

<h2 align="center">Screenshots</h2>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="screenshots/dark/01-home.png" /><img src="screenshots/01-home.png" width="30%" alt="Home screen with demonstration data" /></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="screenshots/dark/02-journal.png" /><img src="screenshots/02-journal.png" width="30%" alt="Journal with demonstration data" /></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="screenshots/dark/03-schedule.png" /><img src="screenshots/03-schedule.png" width="30%" alt="Class schedule with demonstration data" /></picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="screenshots/dark/04-performance.png" /><img src="screenshots/04-performance.png" width="30%" alt="Grades with demonstration data" /></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="screenshots/dark/05-content.png" /><img src="screenshots/05-content.png" width="30%" alt="Content screen with student requests" /></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="screenshots/dark/06-profile.png" /><img src="screenshots/06-profile.png" width="30%" alt="Student profile with demonstration data" /></picture>
</p>

<p align="center"><sub>Version 2.7.1. All names, account details and academic values in the film and screenshots are demonstration data.</sub></p>

<h2 align="center">Download</h2>

<p align="center">
  Get the app from the <a href="https://github.com/nhslo/SatbayevApp-Releases/releases/latest">latest stable release</a>.
</p>

For most modern Android phones, download [app-arm64-v8a-release.apk](https://github.com/nhslo/SatbayevApp-Releases/releases/latest/download/app-arm64-v8a-release.apk). If you are unsure which architecture your phone uses, download [app-release.apk](https://github.com/nhslo/SatbayevApp-Releases/releases/latest/download/app-release.apk), the universal APK for supported devices. The release also contains architecture-specific packages for devices or deployment tools that require them:

| File | Intended device |
| --- | --- |
| `app-release.apk` | Universal APK; recommended if you are unsure |
| `app-arm64-v8a-release.apk` | Most modern Android phones |
| `app-armeabi-v7a-release.apk` | 32-bit ARM devices |
| `app-x86_64-release.apk` | x86_64 emulators and compatible devices |

## Fewer API requests

We followed the same route on the web and in the Android app: sign in, open Attestation, Class Schedule, Course Materials and Individual Study Plan, and return to Home after each.

- **Signing in and loading Home:** 24 requests on the web, 11 in the app.
- **Opening the four sections:** 26 on the web, 5 in the app. The app reuses recent schedule, transcript and exam data, and still checks course materials and the study plan on entry.
- **Returning to Home:** 60 on the web, 15 each time. The app keeps Home open and sends none.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/api-requests-dark.png" />
    <img src="assets/api-requests-light.png" width="760" alt="API requests on the same route: 110 on the web, 16 on Android" />
  </picture>
</p>

<p align="center"><sub>One account, one run. API requests only, including web preflights. This does not measure server load.</sub></p>

## Legal information

[Software license](LICENSE)  
[Terms of use](TERMS_OF_USE)  
[Privacy policy](PRIVACY_POLICY)

Third-party software notices are available in the application where included and remain governed by their own licenses.

Please do not share passwords or private information in public GitHub issues.

Project contact: [deesfz12@gmail.com](mailto:deesfz12@gmail.com)

GitHub: [@nhslo](https://github.com/nhslo).

<p align="center"><sub>Copyright &copy; 2026 nhslo for original AppSatbayev materials. Third-party rights and applicable GitHub terms remain unaffected. <a href="LICENSE">License details</a>.</sub></p>
