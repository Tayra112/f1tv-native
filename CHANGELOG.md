# Changelog

Each `## <version>` section becomes the release notes of the GitHub release for that version tag.

## 0.3.3 — 2026-12-17

- Replaced the cogwheel text glyph with inline SVG icons in the top bar and player: webOS 4.5 rendered `⚙` as a white box
- The top-right Settings icon now has a proper 56 px click target; the green button still opens the same screen

## 0.3.2 — 2026-12-17

- Added Settings (green button or ⚙ in the top bar): choose a default commentary language once instead of changing it on every stream
- Choosing a language during playback now saves it as the default; "Auto" clears it and restores International English
- Falls back to English when a stream does not offer the saved language
- Fixed the 0.3.1 test-build playback regression: stored replay resume is now applied after playback starts, so streams no longer freeze while buffering on webOS 4.5
- Media/decoder/DRM resources are released when the app is backgrounded, so switching to apps such as Prime Video no longer leaves them starved or crashing
- 0.3.1 was an unpublished test build and is skipped; use 0.3.2

## 0.3.1 — 2026-12-15 (not released)

- Withdrawn internal build for default commentary language; superseded by 0.3.2
- It could freeze a stream while buffering and kept media resources reserved after switching to another app

## 0.3.0 — 2026-12-14

- Bundle Shaka Player 4.3.6 and mux.js 6.3.0 in the app: playback no longer depends on cdnjs/jsDelivr being reachable from the TV
- Replays resume where you stopped; live streams still start at the live edge
- Publish `repo.json`, a webOSbrew manifest and the icon with every release, so the app can be added to Homebrew Channel as a custom repo
- App id changed to `io.github.tayra112.f1tv` (a new package id; the old one stays installed if you had it)
- README: current install commands, Homebrew Channel instructions, and corrected feature notes
- Replaced the placeholder icon with an original generated badge; releases attach a 512×512 version for Homebrew Channel
- Smoke test runs on Windows too (`F1TV_CHROME`) and verifies the library fallback path

## 0.2.10 — 2026-11-08

- Fewer re-pairings: a network error while refreshing (e.g. the TV just woke up and Wi-Fi isn't ready) no longer throws the session away; the app waits for the network and carries on
- Session is refreshed in the background every 3 hours while the app is open
- An expired pair code is replaced by a new one automatically
- Pair screen tip for when F1's login page keeps reloading on the phone

## 0.2.9 — 2026-11-05

- Helmet button in the player: grid of all onboard cameras with car number, team colour and team; the International feed is in it too
- Chart button: tracker, data / live timing and pit lane feeds, with a short description each
- Switch feeds without leaving the player; replays continue at the same moment
- Remote: ▲ reaches the buttons (◀ ▶ + OK), blue opens the onboards, typing a car number (e.g. 1 then 6) jumps straight to that driver
- Feed names in capitals ("TRACKER") are shown as "Tracker"

## 0.2.8 — 2026-11-03

- Progress bar: red knob at the current position; click anywhere on the bar with the pointer to jump there
- Moving the pointer or scrolling shows the bar and controls
- ⚙ button next to the bar opens the commentary-language menu, dropping up from the button (green button still works)

## 0.2.7 — 2026-11-03

- Every video starts on English (International) commentary; the green-button menu changes it for that video only
- Narrower headings: Orbitron only, slightly smaller tabs and titles

## 0.2.6 — 2026-11-03

- Always transmux MPEG-TS to MP4 (the TV reports TS support but then refuses it), fixing older archive videos

## 0.2.5 — 2026-11-03

- Older archive videos (HLS with MPEG-TS segments) play: mux.js is loaded so Shaka converts them to MP4 for the TV
- Progress bar in the player: play/pause state, elapsed and total time, or LIVE and time behind live; stays visible while paused

## 0.2.4 — 2026-11-03

- Audio menu on the green button: pick the commentary by name (International (English), Nederlands, Deutsch, …, natural sound) instead of cycling language codes; the choice is remembered and applied to every stream

## 0.2.3 — 2026-11-03

- Orbitron display font (SIL Open Font License) for the logo, tabs and titles, bundled as static regular/bold cuts
- The whole app in English
- Playback: the PLAY request tries the known header/device-info/provider combinations until one streams and remembers it
- Magic Remote pointer only highlights; the arrow keys and scroll wheel move through the page

## 0.2.2 — 2026-11-03

First public release of the unofficial F1 TV app for LG webOS TVs.

- Sign in with a code on your phone (device-code flow, no password on the TV)
- Browse the F1 TV catalogue like the official apps: home, race weekends with schedule, Archive, Shows; LIVE button when a session is live
- Pick a feed: main broadcast, pit lane, data channel, driver onboards
- Widevine playback through Shaka Player; H.264/AAC up to 1080p; audio language switching
- Runs on webOS 4.5+ (tested on an LG OLED B9, 2019)
