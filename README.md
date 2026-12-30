<p align="center"><img src="docs/assets/icon.png" alt="EmuSilicon app icon" width="128"></p>

# EmuSilicon: play Windows games on Mac, free

[![Download](https://img.shields.io/badge/download-EmuSilicon.dmg-blue)](https://github.com/yabdelsa2862-lab/EmuSilicon/releases/download/v0.1.1/EmuSilicon.dmg)
[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-blue)](LICENSE)

**EmuSilicon is a free, open-source Mac app that runs Windows games from your Steam library.**
It sets up Wine for you and keeps it out of sight: pick a game and press Play. Games that
already have a Mac version open through Steam as usual.

### [⬇ Download EmuSilicon 0.1.1 beta](https://github.com/yabdelsa2862-lab/EmuSilicon/releases/download/v0.1.1/EmuSilicon.dmg) (3 MB)

> [!NOTE]
> This is an early beta. Two Windows games have been tried so far, so expect some games not to work.

**Website:** [yabdelsa2862-lab.github.io/EmuSilicon](https://yabdelsa2862-lab.github.io/EmuSilicon/)

EmuSilicon is the Mac sibling of [EmuPC](https://github.com/yabdelsa2862-lab/EmuPC), which plays Windows games on iPhone and iPad.
It was called "EmuPC for Mac" until version 0.1.1.

## You need

- A Mac with Apple silicon (M1 or later) and macOS 26 or later
- Rosetta
- The Steam app for Mac, signed in at least once. EmuSilicon reads your game list from it.

## Install

1. Open `EmuSilicon.dmg` and drag EmuSilicon to Applications.
2. Open EmuSilicon. macOS will block it, because this beta isn't notarized by Apple.
   Go to **System Settings › Privacy & Security** and press **Open Anyway**.
3. Follow the setup. It downloads about 320 MB, then asks you to sign in to Steam with a
   code or your password.

### Coming from EmuPC for Mac 0.1?

Install EmuSilicon, open it, then move the old EmuPC app to the Trash. Your games, saves and Steam
sign-in stay. macOS may ask for your Mac password once so EmuSilicon can use the saved sign-in.

## What it does

- Shows your Steam library in a native Mac interface
- Downloads and runs Windows games that have no Mac version
- Draws DirectX 11 through Apple's Metal
- Syncs Steam Cloud saves before and after each game, and keeps a backup of anything it replaces
- Has an optional FPS counter
- Marks games whose anti-cheat is known to block them

## Games tried

| Game | Result |
|---|---|
| R.E.P.O. | Reaches its menu and keeps running, 144 FPS |
| PEAK (DirectX 11 option) | Reaches the Airport, joins an online room, about 50 FPS |

Tried another one? [Tell us how it went](https://github.com/yabdelsa2862-lab/EmuSilicon/issues/new/choose),
even if it didn't start.

## Known limits

- Games that need DirectX 12 don't work.
- Many games with anti-cheat won't start.
- Uploading Steam Cloud saves hasn't been tested yet. You can turn cloud saves off for each game.
- Only Steam is supported on the Mac.

## FAQ

**Can I play Windows Steam games on a Mac without Windows?**
Some of them. EmuSilicon uses Wine, which runs Windows programs without a copy of Windows, and
turns DirectX into Metal. You need to own the game on Steam.

**How is it different from CrossOver or Whisky?**
They use the same idea. EmuSilicon is only for Steam games: it shows your library, downloads the
game and starts it, with no bottles to set up. CrossOver is a paid app that supports far more software.

**Does it work on Intel Macs?**
No. It needs Apple silicon.

**Is it safe to press Open Anyway?**
The source is all here, so you can read it or build the app yourself. The release page lists the
download's SHA-256 so you can check that your copy is the same file.

## Build it yourself

See [mac/README.md](mac/README.md). The Mac app is in [`mac/`](mac), the Steam code it shares with
the iPhone app is in [`app/Madeira/`](app/Madeira), and the game launcher is in [`madeira-dock/`](madeira-dock).

## Credits and license

EmuSilicon is built on [Madeira](https://github.com/willfaust/Madeira) by Will Faust and its contributors,
[Madeira Dock](https://github.com/125hz/madeira-dock), [Wine](https://www.winehq.org) and
[DXMT](https://github.com/3Shain/dxmt). It is licensed under [GPL-3.0](LICENSE); see also the
[license exception](LICENSE-EXCEPTION.md) and [third-party notices](THIRD-PARTY-NOTICES.md).

EmuSilicon includes no games, doesn't bypass DRM or anti-cheat, and isn't affiliated with Valve or any
publisher. See the [Terms of Use](TERMS.md).
