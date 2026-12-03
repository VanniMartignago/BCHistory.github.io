---
majorVersion: 21
minorVersion: "21.5"
releaseWave: "2022 release wave 2"
releaseStatus: "General availability"
tags:
  - cloud
  - onprem
  - enhancement
---

# Copy SystemId and data audit fields with DataTransfer.CopyRows

## Description

In AL upgrade code, DataTransfer.CopyRows can copy SystemId and data audit fields when you explicitly map them with AddFieldValue. This preserves record identity and audit metadata during bulk upgrades.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-21-5>)
- [Official documentation](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-data-transfer>)
