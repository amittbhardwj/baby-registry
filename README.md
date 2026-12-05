# Our Little Treasure — Baby Registry

Static one-page baby registry for the gender reveal on **Sunday, December 6, 2026, 4:00 PM**
at 1000 boulevard René-Lévesque, Châteauguay, QC J6K 0K8.

Live at: https://amittbhardwj.github.io/baby-registry/

## Editing

Everything is in `index.html` — no build step, no dependencies beyond Google Fonts.

- **Gift items:** each `<li class="item">` is one row. Copy a row, change the title, the
  `mailto:` subject, and replace `price TBD` with the real price.
- **Remove the draft banner:** delete the `<div class="draft">…</div>` block once real
  items and prices are in.
- **RSVP / reserve email:** search and replace `amitt.bhardwj@gmail.com`.
- **Event details:** the `#details` section.

## Deploy

GitHub Pages builds from `main` (root). Push and it's live in under a minute:

```sh
git add -A && git commit -m "update registry" && git push
```

## QR code

The invitation's QR code points to the Pages URL above. If the URL ever changes,
regenerate with `python3 qr.py <new-url>` and re-place it in the invitation box.
