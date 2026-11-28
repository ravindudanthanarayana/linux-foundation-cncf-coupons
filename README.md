# Linux Foundation & CNCF Certification Coupons and Discounts (November 2026)

A community-maintained directory of **Linux Foundation and CNCF coupon codes**, **certification discounts** and **exam voucher** offers for KCNA, KCSA, CKA, CKAD, CKS, LFCS and other Linux Foundation and CNCF certifications.

Each code is checked against official Linux Foundation pages before it is marked as verified. Codes we can't confirm are labelled **unverified**, and codes that have ended are moved to the [coupon history archive](docs/coupon-history.md). All coupon data lives in a single file, [`data/coupons.json`](data/coupons.json), which is validated automatically on every pull request.

> [!IMPORTANT]
> **Last verified: 2026-11-28.** The Linux Foundation **Black Friday & Cyber Week 2026** sale is live until **December 4, 2026, 23:59 UTC**. Individual certifications such as CKA, CKAD and CKS are **50% off** ($445 → $223) with code **`BFCM26CC`**. Source: [official promotion page](https://training.linuxfoundation.org/cyber-week-2026/).

*This is an independent community project. It is not affiliated with, endorsed by, or sponsored by the Linux Foundation or the Cloud Native Computing Foundation (CNCF).*

---

## Table of Contents

- [Active Linux Foundation Coupon Codes](#active-linux-foundation-coupon-codes)
- [Unverified Community and Partner Codes](#unverified-community-and-partner-codes)
- [Certification-Specific Discounts](#certification-specific-discounts)
  - [KCNA Coupon Code](#kcna-coupon-code)
  - [KCSA Exam Discount](#kcsa-exam-discount)
  - [CKA Certification Discount](#cka-certification-discount)
  - [CKAD Exam Voucher](#ckad-exam-voucher)
  - [CKS Certification Coupon](#cks-certification-coupon)
  - [Kubestronaut and Bundle Discounts](#kubestronaut-and-bundle-discounts)
- [How to Redeem a Linux Foundation Coupon](#how-to-redeem-a-linux-foundation-coupon)
- [How to Submit a Coupon](#how-to-submit-a-coupon)
- [Coupon Verification Methodology](#coupon-verification-methodology)
- [Frequently Asked Questions](#frequently-asked-questions)
- [Expired Coupon Handling](#expired-coupon-handling)
- [Which Linux Foundation Certification Should You Choose?](#which-linux-foundation-certification-should-you-choose)
- [Official Linux Foundation Links](#official-linux-foundation-links)
- [Disclaimer and Trademark Notice](#disclaimer-and-trademark-notice)
- [Contributing](#contributing)
- [License](#license)

---

## Active Linux Foundation Coupon Codes

These codes come from the official Linux Foundation promotion page and were checked on the date shown. Prices are in USD and may vary in other currencies.

### Black Friday & Cyber Week 2026 (verified)

**Valid:** November 27 – December 4, 2026, 23:59 UTC · **Source:** [training.linuxfoundation.org/cyber-week-2026](https://training.linuxfoundation.org/cyber-week-2026/) · **Last verified:** 2026-11-28

| Coupon code | Discount | Applies to | Example price |
|---|---|---|---|
| `BFCM26CC` | 50% | Individual certification exams, e-learning courses and SkillCreds | CKA / CKAD / CKS: $445 → $223 · KCNA / KCSA: $250 → $125 |
| `BFCM26BUN` | 60% | Cert-only exam bundles and certification + course bundles | CKA + CKAD + CKS: $1245 → $498 |
| `BFCM26PBUN` | 60% | Power Bundles (two certifications + two companion courses) | CKA + CKAD + 2 courses: $1290 → $516 |
| `BFCM26K8S` | 50% | Kubestronaut and Golden Kubestronaut bundles | Kubestronaut Bundle: $1995 → $998 |
| `BFCM26ILT` | 50% | Instructor-led training courses | See official page |
| `BFCM26TOA` | 30% | THRIVE-ONE Annual subscription (first year) | $360 → $252 |
| `BFCM26TOM` | 30% | THRIVE-ONE Monthly subscription (first three months) | See official page |

The official page also lists **certification + THRIVE-ONE Annual bundles at up to 65% off**. These are priced directly, with no code shown. For example, CKA + THRIVE-ONE Annual is $516.

**Official terms (summary):**

- **$100 voucher:** eligible Cyber Week purchases earn a **$100 voucher**. It can be used on an e-learning course, instructor-led course or certification bought between January 1 and October 31, 2027. Redemption emails are sent by December 31, 2026, with one voucher per email address.
- **Restrictions:** pricing applies to new purchases only. It can't be combined with other offers or applied retroactively.
- **Bulk orders:** orders of five or more units of the same product on the same payment method are cancelled.
- Read the full terms on the [official page](https://training.linuxfoundation.org/cyber-week-2026/) before buying.

---

## Unverified Community and Partner Codes

> [!WARNING]
> We **could not confirm** the codes below on an official Linux Foundation page. Third-party publishers and partner programs report them. They may work, may give a different discount, or may have stopped working. **When an official code above covers the same product, use the official code.**

| Coupon code | Reported discount | Applies to (reported) | Notes |
|---|---|---|---|
| `BFCM26CCCT` | 50% | Individual certifications | Partner variant of `BFCM26CC`; reported end date December 4, 2026 |
| `BFCM26BUNCT` | Up to 60% | Certification bundles | Partner variant of `BFCM26BUN` |
| `BFCM26K8SCT` | Up to 60% | Kubestronaut bundles | Partner variant of `BFCM26K8S` |
| `BFCM26ILTCT` | 50% | Instructor-led courses | Partner variant of `BFCM26ILT` |
| `DCUBE30` | 30% (up to 38% on bundles) | Certifications and bundles | Reported partner code; no published end date |
| `COMTECHIES_20` | Not stated | FinOps Foundation certifications at [learn.finops.org](https://learn.finops.org/) | Reported partner code; no published end date |
| `COMBUNDLE25` | Not stated | CKA + CKAD + CKS and CKA + CKS bundles | Reported partner code; no published end date |

Can you confirm or rule out one of these codes? Please [report it](../../issues/new/choose).

---

## Certification-Specific Discounts

Each certification has its own page with exam details, the current discount, and a link to its official page. During the current sale, all five certifications below are covered by `BFCM26CC` (individual exam) or `BFCM26BUN` (bundles).

| Certification | Format | Duration | List price | Current verified code | Details |
|---|---|---|---|---|---|
| **KCNA** – Kubernetes and Cloud Native Associate | Multiple choice | 90 min | $250 | `BFCM26CC` (50%) | [KCNA coupon page](coupons/kcna.md) |
| **KCSA** – Kubernetes and Cloud Native Security Associate | Multiple choice | 90 min | $250 | `BFCM26CC` (50%) | [KCSA coupon page](coupons/kcsa.md) |
| **CKA** – Certified Kubernetes Administrator | Performance-based | 2 hours | $445 | `BFCM26CC` (50%) | [CKA coupon page](coupons/cka.md) |
| **CKAD** – Certified Kubernetes Application Developer | Performance-based | 2 hours | $445 | `BFCM26CC` (50%) | [CKAD coupon page](coupons/ckad.md) |
| **CKS** – Certified Kubernetes Security Specialist | Performance-based | 2 hours | $445 | `BFCM26CC` (50%) | [CKS coupon page](coupons/cks.md) |

The list prices, formats and durations come from the official certification pages, checked on 2026-11-28. Every exam above includes one free retake and 12 months of exam eligibility, and each certification is valid for 2 years.

### KCNA Coupon Code

The **KCNA (Kubernetes and Cloud Native Associate)** is an entry-level, multiple-choice exam that covers Kubernetes and cloud native fundamentals. It has no prerequisites. During Cyber Week 2026, **`BFCM26CC`** takes the KCNA exam from $250 to $125. The **KCNA + CKA** and **KCNA + KCSA** bundles are 60% off with `BFCM26BUN`. → [Full KCNA coupon details](coupons/kcna.md)

### KCSA Exam Discount

The **KCSA (Kubernetes and Cloud Native Security Associate)** is an entry-level, multiple-choice exam on Kubernetes and cloud native security. During Cyber Week 2026, **`BFCM26CC`** gives 50% off the KCSA exam, and the **KCSA + CKS** bundle drops from $645 to $258 with `BFCM26BUN`. → [Full KCSA discount details](coupons/kcsa.md)

### CKA Certification Discount

The **CKA (Certified Kubernetes Administrator)** is a hands-on, 2-hour, command-line exam for Kubernetes administrators. It includes two killer.sh simulator sessions. **`BFCM26CC`** cuts the CKA from $445 to $223, and the **CKA + CKAD + CKS** bundle is $498 with `BFCM26BUN`. → [Full CKA discount details](coupons/cka.md)

### CKAD Exam Voucher

The **CKAD (Certified Kubernetes Application Developer)** is a performance-based exam on designing, building and deploying applications on Kubernetes. **`BFCM26CC`** brings the CKAD exam voucher from $445 to $223, and the **CKA + CKAD** bundle is $330 with `BFCM26BUN`. → [Full CKAD voucher details](coupons/ckad.md)

### CKS Certification Coupon

The **CKS (Certified Kubernetes Security Specialist)** is an advanced, performance-based exam. Before attempting it, you must have passed the CKA. **`BFCM26CC`** gives 50% off the CKS exam, and the **CKA + CKS** bundle is $330 with `BFCM26BUN`. → [Full CKS coupon details](coupons/cks.md)

### Kubestronaut and Bundle Discounts

Bundles usually save more than individual coupons. During Cyber Week 2026:

- **Kubestronaut Bundle** (KCNA, KCSA, CKA, CKAD, CKNE, CKS): $1995 → $998 with `BFCM26K8S`
- **Golden Kubestronaut Bundle:** $4595 → $2298 with `BFCM26K8S`
- **CKA + CKAD + CKS Exam Bundle:** $1245 → $498 with `BFCM26BUN`

→ [All bundle and Kubestronaut discounts](coupons/bundles.md)

---

## How to Redeem a Linux Foundation Coupon

1. Open the product page on [training.linuxfoundation.org](https://training.linuxfoundation.org/certification-catalog/) or on the current promotion page.
2. Select the exam, bundle or course and click **Enroll** or **Buy**.
3. Sign in to (or create) your Linux Foundation account.
4. On the checkout page, enter the coupon code in the **promo/coupon code** field and click **Apply**. Enter it exactly as shown; codes are usually uppercase.
5. Check that the discounted total appears **before** you pay.
6. After purchase, the exam appears in your Linux Foundation training portal. You then have **12 months** to schedule and take it.

**If a code doesn't apply:** check that the product is eligible (some codes are for bundles only), that the promotion hasn't ended, and that you aren't combining it with another offer. Then [report it](../../issues/new?template=report-expired-coupon.yml) so we can update the list.

---

## How to Submit a Coupon

Found a legitimate Linux Foundation discount we're missing?

1. **Open an issue** with the [Submit a coupon](../../issues/new?template=submit-coupon.yml) template. You must include a **public source URL**, ideally an official Linux Foundation, CNCF or LF project page.
2. **Or open a pull request** that adds an entry to [`data/coupons.json`](data/coupons.json) and updates the relevant Markdown pages. The [validation workflow](.github/workflows/validate-coupons.yml) checks your entry automatically.

We do **not** accept private, leaked, employee-only, single-use or otherwise unauthorized codes. See [CONTRIBUTING.md](CONTRIBUTING.md) for the full requirements.

---

## Coupon Verification Methodology

Every entry has one of three statuses:

| Status | Meaning | Requirements |
|---|---|---|
| ✅ **Verified active** | Confirmed on an official source and not yet expired | Official Linux Foundation / CNCF / LF project URL, a `last_verified` date, and an expiry date that hasn't passed |
| ⚠️ **Unverified** | Reported publicly but not confirmed by an official source | Public source of the report; shown separately with a warning |
| ⌛ **Expired** | The promotion has ended | Moved to the [history archive](docs/coupon-history.md) and kept for reference |

**How we verify:**

1. A maintainer opens the cited source and confirms that the **exact code**, the **discount**, the **eligible products** and the **dates** appear on an official page.
2. The entry's `last_verified` date is updated. Verified entries older than 30 days produce a warning so they get checked again.
3. Codes reported only by third parties (for example, partner or affiliate codes) stay **unverified**, even when contributors say they work. A checkout screenshot alone isn't enough to verify a code.
4. On every pull request and once a week, a [GitHub Actions workflow](.github/workflows/validate-coupons.yml) runs [`scripts/validate_coupons.py`](scripts/validate_coupons.py). It fails if a "verified active" code has passed its expiry date, lacks an official source, or is missing from this README.

The validator has no dependencies. Run it locally with:

```sh
python3 scripts/validate_coupons.py
```

---

## Frequently Asked Questions

**Are these Linux Foundation coupon codes official?**
Codes marked **verified** appear on official Linux Foundation pages, and each one links to its source. Codes marked **unverified** come from third parties and aren't confirmed by us or by the Linux Foundation.

**When does the Linux Foundation have its biggest sale?**
In past years, the deepest discounts have come during the **Black Friday & Cyber Monday / Cyber Week** sale in late November, with smaller sales throughout the year. The [coupon history](docs/coupon-history.md) shows when past promotions ran, so you can plan.

**Can I combine two Linux Foundation coupon codes?**
Generally no. Promotional terms usually say the offers can't be combined. Bundles are often the better way to save more.

**How long do I have to take the exam after buying with a coupon?**
The official certification pages list **12 months of exam eligibility** from purchase, plus **one free retake** for the exams covered here.

**Is there a CKA coupon code that works year-round?**
We don't know of any official year-round CKA coupon. Some sites advertise "always-on" partner codes, but we list those as **unverified**.

More questions are answered in the [Coupon FAQ](docs/coupon-faq.md).

---

## Expired Coupon Handling

- Expired codes are **never deleted**. They're set to `"status": "expired"` in [`data/coupons.json`](data/coupons.json) and listed in the [Linux Foundation coupon history](docs/coupon-history.md), which goes back to 2024.
- The history helps you spot **seasonal patterns** (Lunar New Year, Mega May, the October Prime Deal, KubeCon sales, Black Friday) so you can time your purchase.
- If a listed code stops working, please [report it](../../issues/new?template=report-expired-coupon.yml). Include the date you tried it and the error message.
- Historical entries from community listings say so clearly. Where only the month is known, their dates are marked as approximate.

---

## Which Linux Foundation Certification Should You Choose?

| Role | Recommended certifications |
|---|---|
| DevOps engineer | LFCS, CKA, CKAD, CKS |
| Software developer | CKAD, LFCS |
| Cloud / platform engineer | KCNA, CKA, CKAD, CKS |
| Security engineer | KCSA, CKS, LFCS |
| New to cloud native | KCNA, then KCSA or CKA |

The [Linux Foundation certifications guide](docs/linux-foundation-certifications.md) explains each exam, its prerequisites and a sensible study order.

---

## Official Linux Foundation Links

- [Linux Foundation certification catalog](https://training.linuxfoundation.org/certification-catalog/)
- [Current promotion: Black Friday & Cyber Week 2026](https://training.linuxfoundation.org/cyber-week-2026/)
- [Linux Foundation Training blog (announces sales)](https://training.linuxfoundation.org/blog/)
- [Certification candidate handbook](https://docs.linuxfoundation.org/tc-docs/certification/lf-handbook2)
- [Kubestronaut program (CNCF)](https://www.cncf.io/training/kubestronaut/)
- [Tux Rewards program](https://training.linuxfoundation.org/tux-rewards/)

---

## Disclaimer and Trademark Notice

This is an **independent, community-maintained project**. It is **not affiliated with, endorsed by, or sponsored by** The Linux Foundation, the Cloud Native Computing Foundation (CNCF), the FinOps Foundation or any other Linux Foundation project.

We don't sell anything, and we don't guarantee that any code will work. Discounts, prices and terms are set by the Linux Foundation and can change without notice. **Always check the final price at checkout and read the official terms before you buy.**

Linux Foundation, CNCF, Kubernetes, KCNA, KCSA, CKA, CKAD, CKS, LFCS, Kubestronaut and related names and logos are trademarks or registered trademarks of The Linux Foundation and/or its affiliates. They're used here only to identify the certifications discussed. See the [Linux Foundation trademark usage guidelines](https://www.linuxfoundation.org/legal/trademark-usage).

---

## Contributing

Contributions are welcome. The most helpful ones are new official promotions, corrections and reports of expired codes. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request, and see [SECURITY.md](SECURITY.md) to report sensitive issues such as leaked or unauthorized codes.

## License

Released under the [MIT License](LICENSE).
