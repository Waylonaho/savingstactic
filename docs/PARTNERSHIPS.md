# SavingsTactic partnership tracker

Last updated: 2026-12-31. This file tracks SavingsTactic only. An inquiry or a staged form is not an application approval. Keep `src/data/affiliates.ts` unchanged until a program is officially approved.

## Direct outreach

The four emails below were sent from `partners@savingstactic.com` through Brevo on **2026-12-31**, each with the subject **SavingsTactic partnership inquiry — direct affiliate program**. Brevo returned HTTP 201 and a message ID for each; this confirms API acceptance, not delivery or partner approval. All request a direct or alternate-network option instead of Impact.

| Program | Contact and official reference | Status | Brevo message ID | Follow-up if no reply |
| --- | --- | --- | --- | --- |
| Kikoff | `partnerships@kikoff.com`; [official contact](https://about.kikoff.com/press) | Inquiry sent; application and approval pending. | `<202612310942.60513243169@smtp-relay.mailin.fr>` | 2027-01-07 |
| Self | `partnerships@self.inc`; [official partnership contact](https://www.self.inc/blog/self-financial-strengthens-commitment-to-creating-credit-access) | Inquiry sent; application and approval pending. | `<202612310942.77720998413@smtp-relay.mailin.fr>` | 2027-01-07 |
| Upside | `affiliate@upside.com`; [official terms](https://www.upside.com/data-and-security/terms) | Skipped Impact; inquiry sent for a non-Impact route. The registry has no approved destination URL. | `<202612310942.54336690293@smtp-relay.mailin.fr>` | 2027-01-07 |
| Rocket Money | `affiliates@rocketmoney.com`; [affiliate page](https://www.rocketmoney.com/affiliates) | Skipped Impact; inquiry sent for a non-Impact route. Application and approval pending. | `<202612310942.57530860037@smtp-relay.mailin.fr>` | 2027-01-07 |

## Website and property checks — 2026-12-31

| Network | Account or application email | Website and identifier | Result and remaining action |
| --- | --- | --- | --- |
| CJ Affiliate | `waylonaho.sfg@gmail.com` | Existing active SavingsTactic website property `101910208`, URL `https://savingstactic.com` | The submitted Experian application identifies publisher account `8083881`; no property selector was shown, so its association with SavingsTactic is not confirmed. |
| Awin | `waylonaho@gmail.com` | `https://www.savingstactic.com` under existing Field Season HQ publisher account `2414755`; promotional-space DOM item ID `3698533` | Saved and selected for the Credit Karma application. Ownership verification remains **unconfirmed**: **Verify Site** closed without feedback, and after reload the shield still said `Verify https://www.savingstactic.com`. Recheck later or contact Awin support if unchanged. [Awin says site verification is not currently mandatory](https://success.awin.com/s/article/how-do-i-verify-my-sites). |
| IdentityIQ / Everflow | `partners@savingstactic.com` (application contact) | Submitted `www.savingstactic.com` and promotional URL `www.savingstactic.com/credit/`; no property ID shown | Individual application submitted for review. Payment method was `None`; payout setup and any required tax information remain outstanding. |
| SmartCredit / PartnerHub | `partners@savingstactic.com` (application contact) | Submitted `https://www.savingstactic.com`; no property ID shown | Individual application submitted. PartnerHub showed account setup reaching 100% and a login button; account access and program approval remain to be confirmed. |

**Awin file deployment:** [PR #8](https://github.com/Waylonaho/savingstactic/pull/8) merged on 2026-12-31 at 09:57:45 UTC as `9c128455a56a4e7320c973150d881b620cb10061`. Production deployment `dpl_3p8JAgt7y8pMTim9A3aZw98VbvNt` was **READY** for that commit. On 2026-12-31, the [verification file](https://www.savingstactic.com/3c8a39bca9126567da97b6b8a2bdb690.html) returned HTTP 200 and matched the downloaded Awin file byte-for-byte (53 bytes; SHA-256 `74ddac1a4d0c49205e01384a43fcf51b14008f01ae340e01a4e3bbbc1581d766`). The apex host redirected to the `www` URL; `/`, `/credit`, `/sitemap.xml`, and `/robots.txt` each returned HTTP 200. The live file alone does not establish Awin verification.

## Applications and previous inquiry

### SmartCredit — PartnerHub

- **Application:** [Partner enrollment](https://partnerhub.consumerdirect.com/partner-enrollment).
- **Entity and status:** Submitted 2026-12-31 at approximately 10:23 UTC as individual **Waylon Jeremy Aho**, entered in the required Company Name field. The welcome page said “We're Setting Up Your PartnerHub Account” and reached 100%; it then offered **Login to PartnerHub**. Submission GUID `6a34fb66-74d9-4d83-8965-a78fff62dea1`. Approval and active tracking link were not confirmed. The individual certification was confirmed by the user on 2026-12-31; no LLC certification was made.
- **Observed offer:** $24.99 client retail price, form-displayed commission up to $8.49 after a trial converts to a paid subscription, $1 seven-day trial, and estimated 10 enrollments/month. Cookie length not shown.
- **Next action:** Complete PartnerHub account access through the partner email and check program approval and tracking details. Do not publish a tracking link without separate review.

### IdentityIQ — direct Everflow

- **Application:** [IdentityIQ affiliate signup](https://idiq.everflowclient.io/affiliate/signup).
- **Entity and status:** Submitted 2026-12-31 at approximately 10:24 UTC as **Individual**, Business/Legal Name **Waylon Jeremy Aho**. Confirmation: “Thank you for your submission. We are reviewing your information and will contact you soon. IDIQ Affiliate Marketing Team.” No application ID shown; approval is not confirmed.
- **Application details:** Payment method `None`; no bank or tax values entered. Network **No**, internal website traffic **Yes**, estimated **50 per day**, organic SEO/editorial/interactive tools, no incentive, PPC or brand bidding. Payout and cookie terms were not shown. IDIQ requires approved creative and places restrictions on marketing.
- **Next action:** Await review and complete payout setup and any tax information requested before receiving payouts. If choosing Direct Deposit, the form marked bank name, bank address, account name, account number and routing number required; Tax ID/VAT or SSN had no required marker. No values are recorded here.

### Experian — CJ Affiliate

- **Application:** [CJ advertiser join screen](https://members.cj.com/member/accounts/publisher/affiliations/joinprograms.do?onJoin=clickSearch&advertiserId=2591819&publisherId=8083881&norefresh=true); advertiser ID `2591819`.
- **Entity and status:** Submitted 2026-12-31 at approximately 10:13 UTC under the existing CJ account displayed as **Waylon aho**, publisher `8083881`. Confirmation: “Application submitted for review”; CJ says the advertiser approves manually and sets status to “Pending Application”. The Pending Applications search subsequently listed Experian as “Applied 31-Dec-2026”. No separate application ID shown. No specific legal-entity field was presented.
- **Property and offer:** The account-level join screen showed no property selector. SavingsTactic property `101910208` is active, but association with this application is unconfirmed. CJ displayed sale commissions of $12–$31 and lead commissions of $12–$50; exact product-specific payout and cookie length were not established. Listing products include Boost, CreditWorks $1 Trial, Personal Loans, Auto Insurance, SubX, CreditMatch and Smart Money. Search marketing requires express written permission under the displayed special terms.
- **Next action:** Await manual review and confirm SavingsTactic property association and applicable product terms before promotion.

### Credit Karma — Awin

- **Network/listing:** Awin; advertiser ID `66532`. The observed account is Field Season HQ, publisher ID `2414755`; SavingsTactic is now listed there as a promotional space, DOM item ID `3698533`.
- **Entity and status:** Submitted 2026-12-31 at approximately 10:11 UTC using the existing Field Season HQ account as expressly authorized, with SavingsTactic space `3698533` selected. No separate entity field was shown. Awin confirmed “Thanks. Your request to join has been sent to the advertiser”; after reload the listing showed “(Pending)” and “Pending Approval”. No application ID shown.
- **Observed offer:** Program page showed $7 per new member and 30-day attribution, plus separate event rates; these are listing terms, not a confirmed personal payout. Website/app traffic is allowed; social media, SMS and email are excluded.
- **Next action:** Await approval. Site verification remains unconfirmed despite the live file: the shield reads exactly `Verify https://www.savingstactic.com`; recheck or contact Awin if unchanged. The added space is not a separate SavingsTactic publisher account.

### Grow Credit — direct inquiry

- **Contact:** [Official partnership inquiry form](https://get.growcredit.com/partnerships/).
- **Status:** Inquiry requesting a non-Impact route was received; the form confirmed it would contact the sender within five business days. This is an inquiry, not an application or approval.
- **Sent / follow-up:** Confirmation occurred before the 2026-12-31 outreach; the exact send date was not documented. Follow up after confirming the original send date or checking for a response at `partners@savingstactic.com`; a precise seven-day date cannot be calculated from the available record.

## Existing registry entries

The following are labeled `approved` in `src/data/affiliates.ts`: cred.ai, Amazon Associates product entries, Ibotta, Fetch, Rakuten, PrizeRebel, and the first-party SavingsTactic Digital Gumroad product. A registry label alone is not independent proof of a program's current approval, terms, or availability. cred.ai uses [cred.ai](https://www.cred.ai); no separate application or inquiry date is documented here. Upside is labeled `url-pending` in the registry. No registry entries were changed for this tracker.
