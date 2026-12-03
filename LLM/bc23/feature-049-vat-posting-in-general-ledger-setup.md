# VAT posting in General Ledger setup

## Properties

- **BC major version** 23
- **BC minor release** 23.2
- **Release wave** 2023 release wave 2
- **Change** Enhancement
- **Product area** Legislation
- **Functional area** Finance
- **Status** General availability
- **Preview** November 2023
- **GA** December 2023
- **Cloud** Yes
- **On-premises** Yes

## Description

VAT Setup defines a company-wide permitted VAT date range independently of general ledger posting dates. User Setup can override that range for individual users. Business Central blocks documents and journals with a VAT date outside the permitted range. On upgrade, the new company settings inherit the existing general ledger posting date limits.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-23-2>)
- [Official documentation](<https://learn.microsoft.com/en-us/dynamics365/business-central/finance-setup-vat>)
- [Blog source](<https://yzhums.com/43658/>)
