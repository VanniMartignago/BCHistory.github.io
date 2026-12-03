# Resolve creator and modifier names through system audit FlowFields

## Properties

- **BC major version** 29
- **BC minor release** 29.0
- **Release wave** 2026 release wave 2
- **Change** Addition
- **Product area** Development
- **On-premises** Yes

## Description

AL runtime 18.0 adds four read-only system FlowFields that resolve the creator and last modifier user IDs to user names or full names. The fields are SystemCreatedByUserName, SystemCreatedByFullName, SystemModifiedByUserName, and SystemModifiedByFullName. Extensions can read these values directly from the record instead of resolving the audit user IDs separately.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-table-system-fields#audit>)
- [Official documentation](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-table-system-fields>)
- [Blog source](<https://yzhums.com/75896/>)
