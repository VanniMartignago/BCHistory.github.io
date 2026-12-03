---
majorVersion: 29
minorVersion: "29.0"
releaseWave: "2026 release wave 2"
productArea: "Development"
releaseStatus: "General availability"
gaDate: "October 2026"
tags:
  - cloud
  - onprem
  - enhancement
---

# Evolve AL interfaces with default implementations

## Description

AL interfaces can define methods with a default body. Implementing codeunits can override the method or inherit the default behavior. This lets extension authors add an optional method to a published interface while preserving compatibility with existing implementations. Methods without a body still require an implementation.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-29-0>)
- [Blog source](<https://daxly.io/blog/al-interface-default-implementations/>)
