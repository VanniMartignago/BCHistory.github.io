# Cloud availability audit V229 — 2026-12-14

Baseline V228; resulting V229. Added: 0. Modified: 89 cloud availability values.

## Explicit on-premises exclusions — cloud No (5)

- Remove the legacy on-premises Help Server component
- Deprecate the Business Central Server Administration tool
- Improve Sync-NavApp upgrades for environments with many companies
- Improve Sync-NavTenant upgrades for environments with many companies
- Sync extensions with the CommitPerTable option in Sync-NavApp

The first two entries describe on-premises-only components. The three Sync-NAVApp/Sync-NAVTenant entries concern the Business Central Administration Shell, which Microsoft identifies as administering on-premises deployments: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/administration-shell . Existing No values were preserved.

## Default cloud Yes (84)

These values apply the user-requested BC 15+ convention; they do not represent individually verified availability and do not change release or planned status.

- Access modifiers
- Switzerland — QR-Bill management
- Use Business Central build artifacts with generic Docker images
- Track record creation and modification with data audit system fields
- Export consolidation files for Dynamics 365 Finance
- Process OData batch requests as a transaction
- Transfer data in bulk in AL upgrade code
- Extend the currency exchange rate adjustment process
- Extend G/L entry aggregations when posting invoices
- Austria - Enable SAF-T audit file format
- France - Install French localization as an extension to the base app
- Germany - Export euBP with audit files export
- Iceland - Enable SAF-T audit file format
- New EET Integration in Czechia
- Start using the new non-deductible VAT framework in Belgium
- Self-billing enablement
- Add an interim approver when you submit an expense report
- Create expense reports per trip automatically
- Configure and use bonded locations for excise duty calculations
- Use approvals with fixed asset journals
- Use batch totals for payment journals
- Use complex calculation methods for excise duties
- Match sandbox database configuration to production
- Agent can process vendor credit notes
- Add EUDR certification information
- Remove ability to upload and install PTEs from Extension Management page
- United States - EFT improvements
- United States - Tax improvements
- Australia - Taxable payments annual report
- United Kingdom - Resubmit a VAT return
- Show page notifications during agent review
- Share packaged resources between apps
- Include AL system symbols with Business Central Server
- Deprecation of the legacy Custom Report Layouts page
- Spain — Use regional SII endpoints
- Recent Record virtual table
- Removal of the legacy Custom Report Layouts page
- Remove SOAP publishing for Microsoft UI pages
- Remove OData publishing for Microsoft UI pages
- Remove the legacy Windows client
- Replace legacy user personalization and profile configuration
- Remove the legacy Excel COM add-in
- Remove Windows-client programmatic printing
- Allow gaps in number series
- Deprecate ADAL and Azure AD Graph for Business Central integrations
- Register work-center capacity in seconds
- Configure advanced planning parameters in Essentials
- Use read-only database access for frequently used reports
- Disable legacy Integration Records generation
- Deprecate .NET Framework-based add-ins
- Warn against exposing UI pages as SOAP endpoints
- Remove OData V3 support
- Replace the Universal Windows Platform client with a progressive web app
- Stop allowing StartSession in upgrade or install contexts
- Remove the beta version of standard APIs
- Remove the beta version of Automation APIs
- Remove legacy Outlook data synchronization
- Deprecate nativeInvoicing APIs
- Resolve creator and modifier names through system audit FlowFields
- Norway — Improve EHF Billing 3.0 for finance charge memos and reminders
- Italy — Show Activity Code fields
- Improve telemetry for directory creation failures
- Item - ABC Analysis report
- ABC Analysis report in the Inventory Power BI app
- Use the modular System Application foundation in AL extensions
- Inspect global variables faster in the debugger
- Set dimension codes when inserting dimension values through web services
- Improve memory allocation during server startup
- Improve thread allocation for web service endpoints
- Improve Copilot performance
- Use Sticky Scroll in the AL editor
- Go to definition from the AL Rec keyword
- Include ClientType in telemetry event RT0019
- Include SQL row and statement metrics in telemetry event RT0018
- Import and export configuration packages with special characters in field names
- Reclaim memory allocated by memory streams
- Send multiple documents in SII
- Set inherent permissions on AL objects
- Use folder paths for control add-in resources
- Define Copilot prompt actions on AL pages
- Read the current call stack without raising an error
- Host a single user control on an AL page
- Remove the standard Business Central API v1.0
- Remove legacy Excel reports from Business Manager and Accountant Role Centers

## Verification

Verified workbook-to-JSON parity on all 1,170 records; checked that no field other than cloud changed, no pre-15 or already-set cloud value changed, and all 89 formerly empty BC 15+ values are populated. Microsoft linked pages and card descriptions were screened for explicit restrictions; 48 linked documentation pages were accessible.
