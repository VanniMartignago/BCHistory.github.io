---
majorVersion: 23
minorVersion: "23.2"
releaseWave: "2023 release wave 2"
productArea: "Legislation"
functionalArea: "Finance"
releaseStatus: "General availability"
previewDate: "November 2023"
gaDate: "December 2023"
tags:
  - cloud
  - onprem
  - enhancement
---

# VAT posting in General Ledger setup

## Description

VAT Setup defines a company-wide permitted VAT date range independently of general ledger posting dates. User Setup can override that range for individual users. Business Central blocks documents and journals with a VAT date outside the permitted range. On upgrade, the new company settings inherit the existing general ledger posting date limits.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-23-2>)
- [Official documentation](<https://learn.microsoft.com/en-us/dynamics365/business-central/finance-setup-vat>)
- [Blog source](<https://yzhums.com/43658/>)
