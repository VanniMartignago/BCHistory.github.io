---
majorVersion: 13
minorVersion: "13.0"
releaseWave: "October 2018"
releaseStatus: "General availability"
gaDate: "October 2018"
tags:
  - onprem
  - replacement
---

# Replace Codeunit 1 with system events

## Description

Replaces the ApplicationManagement codeunit with system event publishers and application integration events so extensions can respond to application lifecycle actions. During upgrades, move customizations to the mapped integration points; Microsoft advises subscribing to integration events near the business logic rather than directly to the new system publishers.

## Sources

- [Primary source](<https://www.microsoft.com/en-us/dynamics-365/blog/it-professional/2018/09/12/new-system-events-replace-codeunit-1-in-business-central-october18-release/>)
