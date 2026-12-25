---
majorVersion: 30
minorVersion: "30.0"
releaseWave: "2027 release wave 1"
productArea: "Development"
releaseStatus: "Planned"
tags:
  - cloud
  - onprem
  - removal
---

# Remove OData publishing for Microsoft UI pages

## Description

Microsoft plans to stop allowing pages defined in apps with Microsoft as the publisher to be published as OData endpoints in version 30.0. This affects integrations that use UI pages from the Base Application, System Application, or other first-party apps. Where a suitable API page exists, move the integration to that API. Microsoft also documents hosting a copy of the affected page in an extension for integrations that still require a page-based OData endpoint.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#remove-ability-to-expose-a-microsoft-page-as-an-odata-endpoint-removal>)
- [Blog source](<https://yzhums.com/77505/>)
