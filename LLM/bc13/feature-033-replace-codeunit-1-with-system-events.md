# Replace Codeunit 1 with system events

## Properties

- **BC major version** 13
- **BC minor release** 13.0
- **Release wave** October 2018
- **Change** Replacement
- **Status** General availability
- **GA** October 2018
- **On-premises** Yes

## Description

Replaces the ApplicationManagement codeunit with system event publishers and application integration events so extensions can respond to application lifecycle actions. During upgrades, move customizations to the mapped integration points; Microsoft advises subscribing to integration events near the business logic rather than directly to the new system publishers.

## Sources

- [Primary source](<https://www.microsoft.com/en-us/dynamics-365/blog/it-professional/2018/09/12/new-system-events-replace-codeunit-1-in-business-central-october18-release/>)
