---
majorVersion: 23
minorVersion: "23.0"
releaseWave: "2023 release wave 2"
productArea: "Governance and administration"
releaseStatus: "Released"
tags:
  - cloud
  - removal
---

# End support for the OAuth password grant in Business Central online

## Description

Business Central online stops accepting the Resource Owner Password Credentials OAuth flow. Integrations that directly collect a user's password must move to a supported authentication flow such as authorization code with MSAL.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#resource-owner-password-credentials-ropc-flow-in-oauth-20-for-business-central-online-removal>)
