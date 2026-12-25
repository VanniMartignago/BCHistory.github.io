---
majorVersion: 26
minorVersion: "26.0"
releaseWave: "2025 release wave 1"
productArea: "Development"
releaseStatus: "General availability"
tags:
  - cloud
  - onprem
  - enhancement
---

# Generate negative keys with AutoSplitKey before the first row

## Description

When AutoSplitKey is enabled and a user inserts a row before the first record, Business Central can generate a negative numeric key so the row sorts first. AutoSplitKey does not currently generate zero. The primary key must be active and its last field must use a supported type.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-autosplitkey-property>)
