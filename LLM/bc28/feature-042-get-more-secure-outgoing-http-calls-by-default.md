# Get more secure outgoing HTTP calls by default

## Properties

- **BC major version** 28
- **BC minor release** 28.0
- **Release wave** 2026 release wave 1
- **Change** Enhancement
- **Product area** Development
- **Status** General availability
- **Cloud** Yes
- **On-premises** Yes

## Description

Adds anti-SSRF validation to AL HttpClient requests to help prevent extensions from making unsafe requests to internal or otherwise restricted network addresses. Developers can review the validation behavior and explicitly configure allowed destinations for legitimate integrations.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-28-0>)
- [Official documentation](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-httpclient#anti-ssrf-validation-for-al-httpclient>)
