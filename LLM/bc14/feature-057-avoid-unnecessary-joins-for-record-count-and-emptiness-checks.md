# Avoid unnecessary joins for record count and emptiness checks

## Properties

- **BC major version** 14
- **BC minor release** 14.0
- **Release wave** Spring 2019
- **Change** Enhancement
- **Product area** Performance improvements
- **Status** General availability
- **GA** April 2019
- **Cloud** Yes
- **On-premises** Yes

## Description

When AL counts records or checks whether they exist on an extended table, the Business Central server skips the companion table join if no filter uses one of the extension fields. This reduces work for applicable queries.

## Sources

- [Primary source](<https://download.microsoft.com/download/5/F/8/5F89087A-3113-411E-925E-E7CCD5445585/Dynamics365_PowerPlatform_ReleaseNotes_April19.pdf>)
