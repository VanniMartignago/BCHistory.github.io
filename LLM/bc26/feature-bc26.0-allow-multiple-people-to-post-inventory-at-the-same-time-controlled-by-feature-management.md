---
majorVersion: 26
minorVersion: "26.0"
releaseWave: "2025 release wave 1"
productArea: "Supply chain management"
functionalArea: "Inventory"
tags:
  - cloud
  - onprem
  - enhancement
---

# Allow multiple people to post inventory at the same time (controlled by \*\*Feature Management\*\*)

## Description

Multiple users can post to inventory at the same time. However, some limitations exist. General ledger postings are still sequential. Business Central applies transactions to one open item ledger entry at a time. This limitation means that, unlike service items, two or more users can't post to the same inventoriable item at the same time. By dynamically assigning entry numbers, the system avoids locking the inventory ledger tables. When the system avoids locking these tables, multiple users or sessions can post to inventory at the same time. This capability supports dependent scenarios, such as posting transfer orders or sales orders concurrently. This feature supports inventory posting. Often, inventory...

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-26-0>)
