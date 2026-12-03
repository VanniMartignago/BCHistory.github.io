---
majorVersion: 27
minorVersion: "27.1"
releaseWave: "2025 release wave 2"
productArea: "Country/region"
countryRegion: "Denmark"
functionalArea: "Finance"
releaseStatus: "General availability"
tags:
  - cloud
  - onprem
  - enhancement
---

# Delete companies from production environments in Denmark

## Description

This feature resolves a long-standing issue for Danish companies that accidentally create nonproduction companies in the production environment using real CVR numbers. Previously, such companies could not be deleted due to Nemhandel validation and compliance with the Danish Bookkeeping Act. By enabling deletion when no general ledger entries exist, businesses can maintain cleaner environments, reduce administrative overhead, and ensure compliance without unnecessary data clutter. In Denmark, companies often create test or nonproduction companies in the production environment using real CVR numbers. Due to Nemhandel validation, these companies become locked and can't be deleted, even if they were created by...

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-27-1>)
