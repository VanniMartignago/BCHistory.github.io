# Switch API change tracking from delta links to webhooks

## Properties

- **BC major version** 24
- **BC minor release** 24.0
- **Release wave** 2024 release wave 1
- **Change** Replacement
- **Product area** Development
- **Status** Released
- **Cloud** Yes
- **On-premises** Yes

## Description

Business Central removes server support for API delta links. Microsoft APIs no longer enable ChangeTrackingAllowed. Integrations that used delta links to retrieve changes should switch to webhook subscriptions and retrieve affected records after receiving a notification.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#support-for-delta-links-with-apis-removed>)
