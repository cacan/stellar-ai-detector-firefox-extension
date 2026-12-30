<p align="center">
  <img src="assets/banner.png" alt="Stellar AI Detector Firefox Extension banner" width="1280" />
</p>

<h1 align="center">Stellar AI Detector for Firefox</h1>

<p align="center">
  <strong>Calibrated AI writing detection for English and Croatian right inside your Firefox sidebar.</strong><br />
  Free download | 200 free trial checks | No card needed | Zero raw-text storage
</p>

<p align="center">
  <a href="https://github.com/cacan/stellar-ai-detector-firefox-extension/releases/latest"><img alt="Latest Release" src="https://img.shields.io/github/v/release/cacan/stellar-ai-detector-firefox-extension?style=flat-square&color=38bdf8" /></a>
  <img alt="Firefox MV3" src="https://img.shields.io/badge/Firefox-Manifest%20V3-f97316?style=flat-square" />
  <img alt="Languages EN HR" src="https://img.shields.io/badge/i18n-EN%20%7C%20HR-0ea5e9?style=flat-square" />
  <img alt="License MIT" src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" />
</p>

<p align="center">
  <a href="https://detector.stellar-insights.com/en/">Web App (EN)</a> &middot;
  <a href="https://detector.stellar-insights.com/hr/">Web App (HR)</a> &middot;
  <a href="https://detector.stellar-insights.com/en/extension">Extension Page</a> &middot;
  <a href="https://detector.stellar-insights.com/en/pricing">Pricing</a> &middot;
  <a href="https://detector.stellar-insights.com/en/privacy">Privacy</a> &middot;
  <a href="https://detector.stellar-insights.com/docs">API Docs</a> &middot;
  <a href="https://stellar-insights.com">Stellar Insights</a>
</p>

---

## Free Download & Firefox Install

Requires **Firefox 128+** (Desktop or Firefox Developer Edition).

1. Download the latest release ZIP: **[`stellar-ai-detector-firefox-extension.zip`](https://github.com/cacan/stellar-ai-detector-firefox-extension/releases/latest/download/stellar-ai-detector-firefox-extension.zip)**
2. Unzip it to a permanent folder on your computer.
3. Open `about:debugging#/runtime/this-firefox` in Firefox.
4. Under **This Firefox**, click **Load Temporary Add-on...** and select `manifest.json` from the unzipped folder.
5. Press **`Alt+Shift+K`** (or click the toolbar icon) to toggle the sidebar.
6. Sign in with **Google** or a **Magic Link** to unlock your **200 free trial checks** (no card needed).

### Permanent Install (Firefox Developer Edition)

Temporary add-ons loaded via `about:debugging` are removed when Firefox restarts. For persistent loading without waiting for AMO signing, use **Firefox Developer Edition**: open `about:config`, set `xpinstall.signatures.required` to `false`, and install the ZIP from `about:addons` (**Install Add-on From File...**).

## Features

- **Page Extraction with Heading Filter**: Scores the main article body from any web page while dropping short non-sentence subheadings and navigation clutter.
- **Spot-a-bot Thread Ranking**: Scan comment threads on **Reddit**, **Index.hr**, **Hacker News**, **LinkedIn**, **Facebook**, and **YouTube**, automatically expand hidden comments and replies, combine each author's loaded text (OP post + replies, default 100+ words, configurable down to 50), pick which authors to score, and unfold the full scoreboard inline per author. Usernames stay strictly local in your browser.
- **Social Post & Comment Picker**: Interactive DIV picker tailored for Reddit, Facebook, X/Twitter, LinkedIn, YouTube, Bluesky, Mastodon, and Hacker News. Use `ArrowUp` / `ArrowDown` to widen or narrow the selected block.
- **YouTube & Video Transcripts**: Extracts manual or auto-generated captions with language switching and timestamped sentence seek buttons.
- **Selection Scoring**: Right-click or use the sidebar to score any highlighted text passage.
- **Calibrated Verdict & Breakdown**: 220-degree SVG gauge with server-authoritative verdict bands (`Likely human`, `Unsure`, `Likely AI`), three-class distribution (`Human`, `Humanized AI`, `Raw AI`), paragraph scores, inline paragraph Edit & Re-check with `Before -> After` score comparison, and flagged sentence highlights.
- **AI Technical Hints**: Transparent rule-based stylistic markers displayed separately from the calibrated ML score.
- **Bilingual UI & Theme**: Full English (`en`) and Croatian (`hr`) localization with Stellar Dark (default), Light, and Auto themes.

## Privacy & Security

- **2-Way SSO, RAM-Only Token**: Sign in once on the web or in the extension. Short-lived HMAC extension tokens (`st_ext_...`) stay strictly in `storage.session` (RAM only) and are cleared on sign-out or browser close.
- **Zero Raw-Text Storage**: Ordinary scoring requests never store your submitted text.
- **Opt-In Redacted Feedback**: Submitting feedback always opens a client-side PII-redacted preview modal (`[EMAIL]`, `[PHONE]`) before anything is sent.
- **Minimal Permissions**: Production API host permission only (`https://detector.stellar-insights.com/*`); reading arbitrary pages uses optional host permissions granted on demand and revocable in Settings.
- **URL Privacy Rules**: Per-site exclusion toggle in the sidebar, plus automatic exclusion for private/local/webmail domains.

## Repository Structure

```text
manifest.json          Firefox Manifest V3 configuration (sidebar_action + gecko settings)
package.json           Lockstep version metadata
_locales/              EN and HR i18n message catalogs
icons/                 Extension icons (16/32/48/128 px)
src/background.js      Background script, sidebar toggle, auth relay, context menus
src/content/           Social-aware DIV box picker
src/lib/               API client, scoring helpers, extractors, i18n, PII redactor
src/sidepanel/         Sidebar UI (HTML, CSS, JS)
tests/                 Node built-in test suite
tools/                 Version bump, icon, and banner generation helpers
```

## Development & Tests

```bash
node --test tests/extension.test.js tests/scoring.test.js tests/site-extractors.test.js tests/spot-a-bot.test.js tests/youtube.test.js
```

All unit tests run with Node's built-in test runner and require zero external dependencies.

To bump the version in lockstep across `manifest.json` and `package.json`:

```bash
node tools/bump_version.mjs patch
```

## Changelog

See [GitHub Releases](https://github.com/cacan/stellar-ai-detector-firefox-extension/releases) for full release notes and ZIP downloads.

### v0.2.68
- **Initial Full-Parity Firefox MV3 Sidebar Release**: Complete parity with the Chrome extension (`v0.2.68`), adapted for Firefox 128+ `sidebar_action`, `background.scripts`, and `gecko` WebExtension settings (`firefox-extension@stellar-insights.com`).
- **Included Features**: EN/HR localization, 220-degree SVG gauge, AI Technical Hints, 3-hills breakdown, Paragraph Signal Guide with inline Edit & Re-check (`Before -> After` comparison), Page Extractor, Social Box Picker, Spot-a-bot thread ranking, YouTube transcripts, 2-way SSO, and PII-redacted feedback modal.

## Links

- Web App: https://detector.stellar-insights.com/en/
- Croatian Web App: https://detector.stellar-insights.com/hr/
- Extension Page: https://detector.stellar-insights.com/en/extension
- Privacy Policy: https://detector.stellar-insights.com/en/privacy
- Built by [Stellar Insights](https://stellar-insights.com)

## License

MIT License. See [LICENSE](LICENSE).
