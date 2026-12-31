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
| CJ Affiliate | `waylonaho.sfg@gmail.com` | Existing active SavingsTactic website property `101910208`, URL `https://savingstactic.com` | Already present. The Experian terms screen identifies CJ publisher account `8083881`, not a specific promotional property; confirm SavingsTactic association before applying. |
| Awin | `waylonaho@gmail.com` | Added `https://www.savingstactic.com` under existing Field Season HQ publisher account `2414755`; promotional-space DOM item ID `3698533` | Saved and confirmed after reload. The verification file is live, but ownership verification is **not confirmed**: on 2026-12-31, **Verify Site** closed without success or error feedback, and after reload the shield still said `Verify https://www.savingstactic.com`. Recheck later or contact Awin support if it remains unchanged. [Awin says site verification is not currently mandatory](https://success.awin.com/s/article/how-do-i-verify-my-sites). Confirm the intended publisher account before any Credit Karma application. |
| IdentityIQ / Everflow | `partners@savingstactic.com` (application contact) | Staged form: `www.savingstactic.com` and promotional URL `www.savingstactic.com/credit/`; no property ID shown | Already entered in the unsubmitted form. Complete deferred payout fields and review terms; the form has not established a separate publisher account or property. |
| SmartCredit / PartnerHub | `partners@savingstactic.com` (application contact) | Staged form: `https://www.savingstactic.com`; no property ID shown | Already entered in the unsubmitted form. Review final permissions and decide whether to submit; no separate publisher account or property has been established. |

**Awin file deployment:** [PR #8](https://github.com/Waylonaho/savingstactic/pull/8) merged on 2026-12-31 at 09:57:45 UTC as `9c128455a56a4e7320c973150d881b620cb10061`. Production deployment `dpl_3p8JAgt7y8pMTim9A3aZw98VbvNt` was **READY** for that commit. On 2026-12-31, the [verification file](https://www.savingstactic.com/3c8a39bca9126567da97b6b8a2bdb690.html) returned HTTP 200 and matched the downloaded Awin file byte-for-byte (53 bytes; SHA-256 `74ddac1a4d0c49205e01384a43fcf51b14008f01ae340e01a4e3bbbc1581d766`). The apex host redirected to the `www` URL; `/`, `/credit`, `/sitemap.xml`, and `/robots.txt` each returned HTTP 200. The live file alone does not establish Awin verification.

## Staged applications and previous inquiry

### SmartCredit — PartnerHub

- **Application:** [Partner enrollment](https://partnerhub.consumerdirect.com/partner-enrollment).
- **Status:** Pages 1–3 completed and left at the final Submit button; not submitted and no agreement accepted. Selected: $24.99 client retail price (form displayed commissions up to $8.49), $1 seven-day trial, and an estimated 10 enrollments per month.
- **Exact next click/review needed from me:** Open the staged form, review the entered details and final permissions/legal confirmations, then decide whether to click **Submit**. The estimate is not a guarantee.
- **Sent / follow-up:** No application sent; follow-up date not yet applicable.

### IdentityIQ — direct Everflow

- **Application:** [IdentityIQ affiliate signup](https://idiq.everflowclient.io/affiliate/signup).
- **Status:** Business and promotional details, Direct Deposit, network answer **No**, internal website traffic answer **Yes**, and estimated daily volume **50** entered. Traffic is organic SEO, content and interactive tools; no incentive, PPC or brand bidding. Terms remain unchecked and **Apply** has not been clicked. The volume is an estimate, not a guarantee.
- **Exact next click/review needed from me:** On the staged form, enter **bank name, bank address, account name, account number, routing number** and **Tax ID/SSN if required**. The first five are marked required for Direct Deposit; Tax ID/VAT or SSN had no required marker. Then review the terms and decide whether to check **Partner Terms and Conditions** and click **Apply**. Review creative-approval and marketing restrictions first. Complete any verification requested by the form.
- **Sent / follow-up:** No application sent; follow-up date not yet applicable. No bank or tax values are recorded in this tracker.

### Experian — CJ Affiliate

- **Application:** [CJ advertiser join screen](https://members.cj.com/member/accounts/publisher/affiliations/joinprograms.do?onJoin=clickSearch&advertiserId=2591819&publisherId=8083881&norefresh=true); advertiser ID `2591819`.
- **Status:** Staged at Experian special legal terms; not accepted or submitted. SavingsTactic promotional property ID `101910208` is active with URL `https://savingstactic.com`, but its association with this join screen was not confirmed. The join URL identifies publisher account `8083881`, which is not the same identifier as the promotional property.
- **Exact next click/review needed from me:** Verify the application is associated with SavingsTactic rather than Field Season HQ, review Experian's terms and restrictions, and decide whether to click **Accept and Apply**.
- **Sent / follow-up:** No application sent; follow-up date not yet applicable.

### Credit Karma — Awin

- **Network/listing:** Awin; advertiser ID `66532`. The observed account is Field Season HQ, publisher ID `2414755`; SavingsTactic is now listed there as a promotional space, DOM item ID `3698533`.
- **Status:** Not joined; no Credit Karma application submitted. The site addition did not create a separate SavingsTactic publisher account. The verification file is live; Awin ownership verification remains unconfirmed after the 2026-12-31 attempts described above.
- **Exact next click/review needed from me:** Confirm the intended publisher account and property before any Credit Karma application. If a separate SavingsTactic account is preferred, set it up first. Review Credit Karma's current terms and decide whether to apply; do not apply under Field Season HQ without explicit authorization.
- **Observed Awin setup paths:**
  1. From the [user dashboard](https://ui.awin.com/user), choose **Create new publisher account**. The [account setup page](https://ui.awin.com/publisher-signup/us/awin/step1) asks for **Company Name** and **Tax Residency**, followed by displayed stages **Promotional Type**, **Promotional Space**, and **Verification**. The later fields and any verification requirements were not inspected or completed.
  2. In the existing Field Season HQ account, **Account → Promotional Spaces → Add Content Site** ([page](https://ui.awin.com/awin/affiliate/2414755/profile-promotional)) was used to add `https://www.savingstactic.com`, with Finance & Insurance sectors Credit Cards and Personal Banking. This does **not** establish a separate SavingsTactic publisher account or confirm which account an advertiser application would use.
- **Sent / follow-up:** No application sent; follow-up date not yet applicable.

### Grow Credit — direct inquiry

- **Contact:** [Official partnership inquiry form](https://get.growcredit.com/partnerships/).
- **Status:** Inquiry requesting a non-Impact route was received; the form confirmed it would contact the sender within five business days. This is an inquiry, not an application or approval.
- **Sent / follow-up:** Confirmation occurred before the 2026-12-31 outreach; the exact send date was not documented. Follow up after confirming the original send date or checking for a response at `partners@savingstactic.com`; a precise seven-day date cannot be calculated from the available record.

## Existing registry entries

The following are labeled `approved` in `src/data/affiliates.ts`: cred.ai, Amazon Associates product entries, Ibotta, Fetch, Rakuten, PrizeRebel, and the first-party SavingsTactic Digital Gumroad product. A registry label alone is not independent proof of a program's current approval, terms, or availability. cred.ai uses [cred.ai](https://www.cred.ai); no separate application or inquiry date is documented here. Upside is labeled `url-pending` in the registry. No registry entries were changed for this tracker.
