# Contributing

Built a Soccer Robot, improved a part, ported the firmware to a new board? Please share it back.

## Good ways to help

* **Build report** – open an issue with the *Build report* template: your recipe, photos, what was hard.
* **New board profile** – add `firmware/include/boards/<board>.h` + an env in `platformio.ini`.
* **Better parts** – a stronger motor mount, a new shell, a ball sensor. Add STL + STEP (+ DXF for plates)
  and a line in `manifest.json`.
* **Roadmap tasks** – see [docs/autonomy-roadmap.md](docs/autonomy-roadmap.md#concrete-next-tasks).
* **Translations** – docs in Vietnamese, Japanese or any language.

## Rules of thumb

1. One topic per pull request; describe what you tested and on which hardware.
2. Keep `pio test -e native` and `pytest host/tests` green (CI runs both).
3. Safety first: never remove the command watchdog, the kicker pulse limit or the battery cut-off.
4. Only add files you have the right to share under MIT. No vendor CAD, no photos of people without their consent.
5. No secrets: no passwords, Wi-Fi keys, IP addresses or user names in code or config.

By contributing you agree that your contribution is released under the [MIT License](LICENSE).
