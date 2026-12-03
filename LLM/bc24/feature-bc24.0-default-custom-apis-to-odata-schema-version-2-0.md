---
majorVersion: 24
minorVersion: "24.0"
releaseWave: "2024 release wave 1"
releaseStatus: "General availability"
tags:
  - cloud
  - onprem
  - replacement
---

# Default custom APIs to OData schema version 2.0

## Description

Custom API requests default to OData schema version 2.0, which serializes enum names in place of the captions used in version 1.0. Review integrations that depend on caption strings. Clients that support query parameters can explicitly request $schemaversion=1.0 for compatibility.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#schemaversion>)
- [Blog source](<https://www.kauffmann.nl/2024/08/22/custom-apis-and-schemaversion-2-0/>)
