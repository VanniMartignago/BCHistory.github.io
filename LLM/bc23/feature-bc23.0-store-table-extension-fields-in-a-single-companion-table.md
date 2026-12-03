---
majorVersion: 23
minorVersion: "23.0"
releaseWave: "2023 release wave 2"
productArea: "Service and platform"
releaseStatus: "General availability"
previewDate: "September 2023"
gaDate: "October 2023"
tags:
  - cloud
  - onprem
  - enhancement
---

# Store table extension fields in a single companion table

## Description

The server stores fields from all extensions of a table in one companion database table. A read that needs base and extension fields requires at most one join, even when multiple extensions add fields.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/data-loads-faster-server>)
- [Blog source](<https://yzhums.com/43379/>)
