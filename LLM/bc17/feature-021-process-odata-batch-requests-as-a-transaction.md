# Process OData batch requests as a transaction

## Properties

- **BC major version** 17
- **BC minor release** 17.1
- **Release wave** 2020 release wave 2
- **Change** Addition
- **On-premises** Yes

## Description

API clients can request transactional OData batch processing by setting snapshot isolation. If an operation fails, Business Central rolls back changes in the current transaction. An explicit AL commit creates a transaction boundary, so changes already committed can remain.

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-connect-apps-tips#odata-transactional-batch-requests>)
- [Official documentation](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/webservices/use-odata-batch>)
