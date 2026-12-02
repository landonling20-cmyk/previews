# Next Level Web Co. preview builder

- `data.py` — one dict per business in BUSINESSES (slug, name, font, theme, email [optional: leave "" for phone-only leads], phone, address, area, headline, lead, cta, cta_href, facts, services_title, services, hours, current, hook) and REVIEWS {slug: [3 short real quotes]}.
- `build.py` — writes /<slug>/index.html for every business (paths: set OUT to the repo root).
- `shots.py` — desktop (1280 full page) + phone (390x844) screenshots via Playwright + /usr/bin/google-chrome.

Rules: only facts the business lists publicly; reviews must be real public quotes (<15 words, labeled "Google review", no star icons); never invent reviews or ratings. Every page keeps the concept banner and noindex.
