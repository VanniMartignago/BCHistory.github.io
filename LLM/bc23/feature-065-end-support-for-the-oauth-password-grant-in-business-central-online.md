# End support for the OAuth password grant in Business Central online

## Properties

- **BC major version** 23
- **BC minor release** 23.0
- **Release wave** 2023 release wave 2
- **Change** Removal
- **Product area** Governance and administration
- **Status** Released
- **Cloud** Yes
- **On-premises** No

## Description

Business Central online stops accepting the Resource Owner Password Credentials OAuth flow. Integrations that directly collect a user's password must move to a supported authentication flow such as authorization code with MSAL.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#resource-owner-password-credentials-ropc-flow-in-oauth-20-for-business-central-online-removal>)
