# Store table extension fields in a single companion table

## Properties

- **BC major version** 23
- **BC minor release** 23.0
- **Release wave** 2023 release wave 2
- **Change** Enhancement
- **Product area** Service and platform
- **Status** General availability
- **Preview** September 2023
- **GA** October 2023
- **Cloud** Yes
- **On-premises** Yes

## Description

The server stores fields from all extensions of a table in one companion database table. A read that needs base and extension fields requires at most one join, even when multiple extensions add fields.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/data-loads-faster-server>)
- [Blog source](<https://yzhums.com/43379/>)
