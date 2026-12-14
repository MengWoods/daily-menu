# daily-menu

Daily lunch menu near the office (Leppävaara, Espoo) — auto-updated every work day morning.

👉 **View today's menu:** open [`index.html`](index.html) (enable GitHub Pages on this repo to
get a live URL), or read the plain-text [`MENU.md`](MENU.md).

## How it works

- [`config/restaurants.yaml`](config/restaurants.yaml) lists the restaurants and their menu
  page links — **edit this file to add/remove restaurants or change links**.
- [`scripts/fetch_menus.py`](scripts/fetch_menus.py) fetches each restaurant's lunch menu for
  today, tags noticeable ingredients (chicken 🐔, fish 🐟, soup 🍲, rice 🍚, vegetables 🥦, etc.)
  with an emoji, and writes [`MENU.md`](MENU.md) and [`index.html`](index.html).
- **Diet options** highlight matching dishes and keep the full menu visible. Links like
  `index.html#vegan` open with an option pre-selected. Matches are estimated from diet codes
  and ingredient keywords.
- **Pin** keeps a restaurant at the top. **Hide** removes it from the list until you choose
  **Show** under **Hidden restaurants** at the bottom. The chevron folds or unfolds each menu.
  These settings persist in the current browser across menu updates.
- The header shows today's weather and temperature range for Leppävaara from Open-Meteo.
- The Mac dispatches the [GitHub Actions workflow](.github/workflows/update-menu.yml)
  once daily at 08:00 Europe/Helsinki. There is no GitHub cron or automatic retry.
  The generator skips weekends. Manual runs remain available from the Actions tab.

## Run it yourself

```bash
pip install -r scripts/requirements.txt
python scripts/fetch_menus.py
```

If a restaurant's website changes its layout, its parser in `scripts/fetch_menus.py` may need
updating — you can set `parser: manual` in the config to just show a link while that happens.
