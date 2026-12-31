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
- **Status:** Staged at Experian special legal terms; not accepted or submitted. SavingsTactic promotional property ID `101910208` exists, but its association with this join screen was not confirmed.
- **Exact next click/review needed from me:** Verify the application is associated with SavingsTactic rather than Field Season HQ, review Experian's terms and restrictions, and decide whether to click **Accept and Apply**.
- **Sent / follow-up:** No application sent; follow-up date not yet applicable.

### Credit Karma — Awin

- **Network/listing:** Awin; advertiser ID `66532`. The observed account is Field Season HQ, publisher ID `2414755`.
- **Status:** Not joined; no Credit Karma application submitted. Do not apply under Field Season HQ.
- **Exact next click/review needed from me:** Set up or verify a distinct SavingsTactic publisher account and its property, then find Credit Karma in that account, review its current terms and decide whether to apply. Do not apply until Awin confirms the desired account/property association.
- **Observed Awin setup paths:**
  1. From the [user dashboard](https://ui.awin.com/user), choose **Create new publisher account**. The [account setup page](https://ui.awin.com/publisher-signup/us/awin/step1) asks for **Company Name** and **Tax Residency**, followed by displayed stages **Promotional Type**, **Promotional Space**, and **Verification**. The later fields and any verification requirements were not inspected or completed.
  2. Alternatively, the existing Field Season HQ account has **Account → Promotional Spaces → Add Content Site** ([page](https://ui.awin.com/awin/affiliate/2414755/profile-promotional)). Its form asks for **Promotional Space URL**, **Description**, and **Sectors**, including **Finance & Insurance**, then **Add**. This adds a site to the existing Field Season HQ publisher account; it does **not** establish a separate SavingsTactic publisher account or confirm which account an advertiser application would use. No site was added.
- **Sent / follow-up:** No application sent; follow-up date not yet applicable.

### Grow Credit — direct inquiry

- **Contact:** [Official partnership inquiry form](https://get.growcredit.com/partnerships/).
- **Status:** Inquiry requesting a non-Impact route was received; the form confirmed it would contact the sender within five business days. This is an inquiry, not an application or approval.
- **Sent / follow-up:** Confirmation occurred before the 2026-12-31 outreach; the exact send date was not documented. Follow up after confirming the original send date or checking for a response at `partners@savingstactic.com`; a precise seven-day date cannot be calculated from the available record.

## Existing registry entries

The following are labeled `approved` in `src/data/affiliates.ts`: cred.ai, Amazon Associates product entries, Ibotta, Fetch, Rakuten, PrizeRebel, and the first-party SavingsTactic Digital Gumroad product. A registry label alone is not independent proof of a program's current approval, terms, or availability. cred.ai uses [cred.ai](https://www.cred.ai); no separate application or inquiry date is documented here. Upside is labeled `url-pending` in the registry. No registry entries were changed for this tracker.
