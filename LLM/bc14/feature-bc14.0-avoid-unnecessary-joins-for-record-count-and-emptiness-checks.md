---
majorVersion: 14
minorVersion: "14.0"
releaseWave: "Spring 2019"
productArea: "Performance improvements"
releaseStatus: "General availability"
gaDate: "April 2019"
tags:
  - cloud
  - onprem
  - enhancement
---

# Avoid unnecessary joins for record count and emptiness checks

## Description

When AL counts records or checks whether they exist on an extended table, the Business Central server skips the companion table join if no filter uses one of the extension fields. This reduces work for applicable queries.

## Sources

- [Primary source](<https://download.microsoft.com/download/5/F/8/5F89087A-3113-411E-925E-E7CCD5445585/Dynamics365_PowerPlatform_ReleaseNotes_April19.pdf>)
