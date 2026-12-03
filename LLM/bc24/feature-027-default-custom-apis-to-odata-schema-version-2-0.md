# Default custom APIs to OData schema version 2.0

## Properties

- **BC major version** 24
- **BC minor release** 24.0
- **Release wave** 2024 release wave 1
- **Change** Replacement
- **Status** General availability
- **Cloud** Yes
- **On-premises** Yes

## Description

Custom API requests default to OData schema version 2.0, which serializes enum names in place of the captions used in version 1.0. Review integrations that depend on caption strings. Clients that support query parameters can explicitly request $schemaversion=1.0 for compatibility.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#schemaversion>)
- [Blog source](<https://www.kauffmann.nl/2024/08/22/custom-apis-and-schemaversion-2-0/>)
