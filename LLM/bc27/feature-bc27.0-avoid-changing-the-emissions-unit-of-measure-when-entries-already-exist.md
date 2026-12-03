---
majorVersion: 27
minorVersion: "27.0"
releaseWave: "2025 release wave 2"
productArea: "Application"
functionalArea: "Sustainability"
releaseStatus: "General availability"
tags:
  - cloud
  - onprem
  - enhancement
---

# Avoid changing the Emissions Unit of Measure when entries already exist

## Description

This feature safeguards data integrity in sustainability reporting by preventing changes to the Emissions Unit of Measure after you create entries. It helps prevent unit mismatches in the Sustainability Ledger and ensures consistent and reliable emissions tracking across all accounts and periods. To maintain consistency in environmental data, Business Central restricts changes to the Emissions Unit of Measure field on the Sustainability Setup page after entries exist in the Sustainability Ledger. This prevents accidental or intentional changes that could compromise emissions calculations or audit compliance. Previously, you could modify this field at any time, risking mixed units across ledger entries and...

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-27-0>)
