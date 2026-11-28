# Contributing to Linux Foundation Coupons

Thanks for helping keep this directory accurate. This project is only useful if people can trust it, so every contribution has to meet the requirements below.

## Ways to Contribute

| Contribution | How |
|---|---|
| Submit a new coupon or promotion | [Submit a coupon](../../issues/new?template=submit-coupon.yml) issue, or a pull request |
| Report an expired or broken code | [Report an expired coupon](../../issues/new?template=report-expired-coupon.yml) issue |
| Fix a typo, a broken link or outdated exam details | Pull request |
| Add an official source for a historical entry | Pull request that updates `source_url` and `date_confidence` |

## Submission Requirements

A coupon is accepted only if **all** of these are true:

1. **It is public.** It must come from a public, legitimate source, ideally an official Linux Foundation, CNCF or Linux Foundation project page (for example `training.linuxfoundation.org`, `cncf.io`, `events.linuxfoundation.org` or `learn.finops.org`).
2. **It is authorized for general use.** We do **not** accept:
   - private, internal, employee, partner-only or single-use codes
   - codes from leaks, data breaches or scraping private systems
   - codes sent to you personally (for example in a private email or a purchase reward)
   - codes you can't link to a public source
3. **The details are factual.** Include the exact code, discount, eligible products, start and end dates (if published), and the source URL. Don't guess or round discounts up.
4. **There are no tracking links.** Link to official product pages, not to affiliate redirects or URL shorteners.

## Verification Statuses

| Status | When to use it |
|---|---|
| `verified-active` | A maintainer has seen the exact code, discount and dates on an **official** source. Requires `source_type: "official"`, a `source_url` and `last_verified`. |
| `unverified` | The code is publicly reported (for example by a publisher or partner site) but isn't on an official page. **All new third-party submissions start here.** |
| `expired` | The end date has passed, or the code has been confirmed as no longer working. Expired entries are kept for the [history archive](docs/coupon-history.md). |

Only maintainers change an entry to `verified-active`, after checking the source themselves. A screenshot of a working checkout is useful context, but it isn't enough to verify a code on its own.

## Editing the Data

All coupon data lives in [`data/coupons.json`](data/coupons.json) and follows [`data/coupons.schema.json`](data/coupons.schema.json). Every entry has these fields:

```json
{
  "id": "black-friday-cyber-week-2026-bfcm26cc",
  "code": "BFCM26CC",
  "promotion": "Black Friday & Cyber Week 2026",
  "applies_to": "Individual certification exams, e-learning courses and SkillCreds",
  "certifications": ["KCNA", "KCSA", "CKA", "CKAD", "CKS"],
  "discount": "50%",
  "starts": "2026-11-27",
  "expires": "2026-12-04",
  "period": "2026-11",
  "date_confidence": "exact",
  "status": "verified-active",
  "source_type": "official",
  "source_url": "https://training.linuxfoundation.org/cyber-week-2026/",
  "last_verified": "2026-11-28",
  "notes": "Restrictions, exclusions or anything a buyer should know."
}
```

Field notes:

- **`id`**: lowercase and hyphenated, made from the promotion name plus the code. It must be unique.
- **`starts` / `expires` / `last_verified`**: `YYYY-MM-DD` or `null`. Use `null` rather than guessing.
- **`period`**: `YYYY-MM` (or `YYYY`) when the promotion ran. It's used to sort the history page.
- **`date_confidence`**: `exact` if the dates were published, `approximate` if they were inferred, and `unknown` otherwise.
- **`source_type`**: `official`, `third-party` or `community`.
- **`certifications`**: acronyms such as `KCNA` or `CKA`. Use an empty array for codes that aren't tied to an exam, such as courses, subscriptions or events.

Codes are never deleted when they expire. Change `status` to `expired` instead.

## Updating the Markdown Pages

The README and the pages in [`coupons/`](coupons/) are written by hand. When you add or change a **verified-active** code:

1. Add it to the [Active coupon codes](README.md#active-linux-foundation-coupon-codes) table in `README.md`. The validator fails if a verified-active code is missing from the README.
2. Update the matching certification pages in `coupons/` (`kcna.md`, `kcsa.md`, `cka.md`, `ckad.md`, `cks.md`, `bundles.md`).
3. Update the **Last verified** dates you touched.

When a promotion ends:

1. Set each code's `status` to `expired` in `data/coupons.json`.
2. Move the promotion from the README's active section into [`docs/coupon-history.md`](docs/coupon-history.md).
3. Check the "current verified code" columns in the README and the `coupons/` pages.

## Validate Before Opening a Pull Request

```sh
python3 scripts/validate_coupons.py
```

The script uses only the Python standard library (Python 3.9+). The same check runs automatically on every pull request through [GitHub Actions](.github/workflows/validate-coupons.yml), and also once a week so that expired codes get caught.

## Review Process

1. A maintainer checks the cited source.
2. If it is official and current, the entry is marked `verified-active` and published. If not, it is listed as `unverified` or declined.
3. Submissions that can't be traced to a public source, or that look private or leaked, are closed. Leaked codes are handled under [SECURITY.md](SECURITY.md).

## Style

- Write factually and neutrally. Avoid hype such as "best deal ever!!!" or invented urgency.
- Use the official certification names and acronyms.
- Keep claims sourced. If you can't link to it, leave it out.

## Code of Conduct

Be respectful and constructive. Harassment, spam and promotional self-linking aren't accepted, and maintainers may remove contributions that break these rules.

## License

By contributing, you agree that your contributions are licensed under the project's [MIT License](LICENSE).
