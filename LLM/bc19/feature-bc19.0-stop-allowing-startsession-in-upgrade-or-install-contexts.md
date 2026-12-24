---
majorVersion: 19
minorVersion: "19.0"
releaseWave: "2021 release wave 2"
releaseStatus: "Released"
tags:
  - cloud
  - onprem
  - removal
---

# Stop allowing StartSession in upgrade or install contexts

## Description

AL StartSession calls fail immediately inside an upgrade or installation context. Background sessions started this way could independently commit changes that the calling upgrade or installation could not roll back.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#startsession-calls-in-upgrade-or-install-context-fail>)
