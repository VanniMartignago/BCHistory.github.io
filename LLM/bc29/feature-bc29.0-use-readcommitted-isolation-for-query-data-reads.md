---
majorVersion: 29
minorVersion: "29.0"
releaseWave: "2026 release wave 2"
productArea: "Development"
tags:
  - cloud
  - onprem
  - enhancement
---

# Use ReadCommitted isolation for query data reads

## Description

Set the ReadState property of an AL query to ReadCommitted to read committed data without guaranteeing that rows remain unchanged throughout the transaction. This setting applies to queries and is distinct from ReadIsolation on individual records.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-readstate-property>)
