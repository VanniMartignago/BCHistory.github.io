# Performance gain by reducing locks in the database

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

With tri-state locking, AL reads following a write to the same table normally use shared read-committed locks. This lets other sessions read and write concurrently when changes do not conflict. Explicit LockTable calls retain their original behavior. In version 23 on-premises, EnableTriStateLocking must be enabled in the server configuration.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/planned-features#service-and-platform>)
- [Official documentation](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-tri-state-locking>)
- [Blog source](<https://duiliotacconi.com/2023/11/23/461/>)
