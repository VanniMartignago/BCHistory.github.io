# Omit warehouse pick for manual flushing methods (controlled by \*\*Feature Management\*\*)

## Properties

- **BC major version** 26
- **BC minor release** 26.0
- **Release wave** 2025 release wave 1
- **Change** Enhancement
- **Product area** Supply chain management
- **Functional area** Warehouse Management
- **Cloud** Yes
- **On-premises** Yes

## Description

You can manually consume items without picking them, in addition to the existing options of picking and flushing items or only flushing items. This method gives you more flexibility and control over warehouse operations. We're adding the Pick+Manual flushing method to the existing flushing method options. The available methods are: - Manual - Backward - Forward - Pick+Backward - Pick+Forward With these methods, you can ignore the Prod. Consumption Whse. Handling setting on the Location Card page for each item, stockkeeping unit, or production order component line. Automatic flushing methods, like Backward and Forward, typically skip warehouse or inventory picks. This skipping behavior is useful for...

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-26-0>)
