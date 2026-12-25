---
majorVersion: 29
minorVersion: "29.0"
releaseWave: "2026 release wave 2"
productArea: "Development"
releaseStatus: "Released"
tags:
  - cloud
  - onprem
  - removal
---

# Remove SOAP publishing for Microsoft UI pages

## Description

Version 29 removes the ability to publish Microsoft UI pages as SOAP web-service endpoints. Integrations that depend on those endpoints must change their service contract. Microsoft documents hosting a copy of the required page in an extension for integrations that still require page-based SOAP.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#expose-a-microsoft-page-as-a-soap-endpoint-removal>)
