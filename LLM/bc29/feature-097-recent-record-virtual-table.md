# Recent Record virtual table

## Properties

- **BC major version** 29
- **BC minor release** 29.0
- **Release wave** 2026 release wave 2
- **Change** Addition
- **On-premises** Yes

## Description

The Recent Record virtual table (2000000174) lets AL code read the records recently accessed by the current user in the current company. Each entry identifies the table and record and stores when it was last used. Accessing a record again refreshes its timestamp. Extensions can delete history entries, while direct inserts and updates are unsupported.

## Sources

- [Blog source](<https://yzhums.com/76509/>)
