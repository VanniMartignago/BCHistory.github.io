# Business Central research checkpoint

## 2026-12-14 — Cloud availability audit V229

- Applied the BC 15+ cloud convention to the 89 previously empty values: 84 default Yes and five No for on-premises Help Server, Server Administration tool, and Sync-NAVApp / Sync-NAVTenant administration. Preserved all existing Yes/No values and all pre-15 records. Yes is the user-requested default, not proof of separate source verification. Details and Microsoft references are in the V229 changelog. Future/planned records remain planned.

## 2026-12-14 — SaaS availability convention

- From BC 15, assume cloud availability unless the feature description or official Microsoft documentation explicitly excludes it; distinguish assumptions from verified evidence. Applied to the newly added BC 19 Item References record in V228. Other existing blank cloud fields require review against their descriptions and official evidence, especially on-premises-specific features, before applying the default.

## 2026-12-14 — Scheduled batch of 2,500

- Baseline `8ae3e5f483231ff38f64c48dffea8e57b1544690`; completed 34/2,500; remaining 2,466. Review list: `.work/reviews-2500-2026-12-14.txt`. Next: pending review queue.
- Completed URLs:
  - https://msdynamicsworld.com/story/metafile-launches-microsoft-dynamics-partner-program
  - https://msdynamicsworld.com/story/2012-salary-survey-microsoft-dynamics-professionals-looks-pay-demographics-sentiment
  - https://msdynamicsworld.com/story/microsoft-announces-dynamics-customer-excellence-awards-ahead-convergence-2013
  - https://msdynamicsworld.com/story/kcentric-azox-merge-form-k-ecommerce
  - https://msdynamicsworld.com/story/microsoft-beats-q2-estimates-rising-profits
  - https://msdynamicsworld.com/story/former-mbs-exec-quentin-clark-joins-sap-new-cto

  - https://msdynamicsworld.com/story/microsoft-reports-commercial-segment-growth-third-quarter-results
  - https://msdynamicsworld.com/story/join-our-new-survey-fall-2013-microsoft-dynamics-community-trends-and-outlook
  - https://msdynamicsworld.com/story/7-sharepoint-online-upgrades-large-customers
  - https://msdynamicsworld.com/story/microsoft-reports-fourth-quarter-loss-continued-mbs-and-dynamics-revenue-growth
  - https://msdynamicsworld.com/story/microsofts-third-quarter-earnings-beat-expectations-continued-dynamics-revenue-growth
  - https://msdynamicsworld.com/story/microsoft-unlocks-dynamics-erp-knowledge-base
  - https://msdynamicsworld.com/story/two-new-microsoft-data-center-regions-norway-will-support-azure-office-365-dynamics-365
  - https://msdynamicsworld.com/story/global-software-acquires-globe-makers-atlas-reporting-solution
  - https://msdynamicsworld.com/story/former-microsoft-dynamics-gm-fred-studer-jumps-netsuite-cmo
  - https://msdynamicsworld.com/story/german-event-microsoft-dynamics-awarded-jack-morton-worldwide
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-optioncaption-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-entityname-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-entitysetname-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-clustered-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/executioncontext/executioncontext-option
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-ellipsis-property
  - https://msdynamicsworld.com/story/sps-commerce-makes-100-million-acquisition-edi-vendor-data-masons
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-calcformula-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-maintainsiftindex-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-maintainsqlindex-property
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/bank-payment-reconciliations
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/enable-or-disable-item-reference-inventory-setup
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/extend-general-ledger-posting-aggregations-invoice-post-buffer-refactoring
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/improved-user-experience-keep-posting-setup-dimension-issues-going-wrong
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2020wave2/smb/dynamics365-business-central/business-central-teams
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2020wave2/smb/dynamics365-business-central/delete-extension-data
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave1/smb/dynamics365-business-central/data-clean-up-tasks-page
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave1/smb/dynamics365-business-central/improve-approval-processes-via-power-automate

- Unresolved: BC 24 Power Automate approvals description mentions single-record lookup, which is not in its linked release note; check whether this is a distinct capability.
- Unresolved: BC 16.19 BCLicense format support may overlap with the existing BC 22 FLF retirement record; BC 14.33 includes ELSTER, Italian e-invoicing, Digipoort and CFDI changes needing comparison. Both support pages remain queued.
- Unresolved: BC 17.0 and 17.4 Teams app records may overlap; the historical preview and GA records were retained pending a decision about consolidation.
- Unresolved: BC 19 demand forecasts by variant versus existing BC 20 redesigned forecast entry; decide if separate features or release-specific enhancement before changing. URL remains queued: https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/item-variant-code-demand-forecasts

## 2026-12-13 — Requested batch of 500

- Baseline b6f87c3994265d4644e73b00b11086c8ecaf76ac. Completed 293 of 500. Continue from source_archive/pending_urls.py review. Evidence and URLs in .work/reviews-500-dec13.txt.

- Outstanding candidate: BC 14.46 cumulative update 45 adds Registration No. to customers and vendors, while a related contacts feature exists in BC 22.1. Compare lifecycle and determine whether a separate entry is required. BC 14.48 cumulative update 47 has the related contacts change. Both source pages remain queued.
- Outstanding candidate: Microsoft 1099 historical changes include 2018, 2020 and 2022 updates whose eligible functionality and release versions need catalog comparison. Two existing 25.2 IRS 1099 e-filing records have similar titles and need review before any consolidation.
- Outstanding candidate: Shopify Connector guide describes expiring offline tokens and refresh token rotation. Check official release version and catalog coverage; keep source pending.
- Completed URLs for resumption:
  - https://www.kauffmann.nl/2012/04/04/binary-data-with-nav-web-service/
  - https://www.kauffmann.nl/2014/09/24/nav-2015-automatic-deployment-of-net-assemblies/
  - https://waldo.be/2017/12/01/microsoft-dynamics-nav-2018-is-available-for-download/
  - https://waldo.be/2013/02/11/is-my-factbox-visible/
  - https://vjeko.com/2014/10/17/cal-rollback-without-error/
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2019wave2/dynamics365-business-central/add-links-navigation-menu
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2019wave2/dynamics365-business-central/add-notes-links-data
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2019wave2/dynamics365-business-central/resize-columns
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2019wave2/dynamics365-business-central/saving-personalizing-list-views
  - https://www.kauffmann.nl/2018/01/26/dynamics-nav-2018-image-library/
  - https://waldo.be/2018/07/03/crs-al-language-extension-file-management/
  - https://www.kauffmann.nl/2017/12/02/running-nav-docker-containers-on-a-local-hyper-v-virtual-machine/
  - https://www.kauffmann.nl/2017/09/12/how-to-get-access-to-code-in-nav-developer-preview-september-update/
  - https://www.sauravdhyani.com/2018/04/data-upgrade-to-microsoft-dynamics-nav.html

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/demo-tool-data-service-scenarios
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/suggest-next-step-sales-production-orders

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/stop-all-active-tasks-selected-agent
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/sync-images-product-variants-between-business-central-shopify
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/use-checkout-currency-when-create-sales-documents-shopify-orders
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/use-new-sales-document-reports-layout-that-show-carbon-footprint

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/discover-emails-mailbox-that-have-been-processed-payables-agent
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/evaluate-al-coding-agents-bc-bench
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/modernizing-analytical-reports-inventory
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/post-purchase-invoices-drop-shipments-independently-related-sales-invoices
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/reverse-drop-shipments-when-sales-purchase-documents-arent-invoiced
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/send-posted-sales-shipments-return-receipts-email
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/set-default-e-document-type-vendor-templates
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/use-carbon-footprint-oioubl-e-invoicing-format
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/use-payment-practices-uk-localization
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/use-payments-e-document-framework

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/new-contoso-coffee-demo-dataset-intrastat-czechia
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/print-audit-trail-report
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/require-approvals-sustainability-journals
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/set-up-clearance-model-e-documents-framework
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/tenant-administrators-set-feature-management-switches-api
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/track-energy-consumption-sustainability
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/use-account-payables-administrator-role-center
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/use-admin-permission-set-e-documents
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/use-e-documents-shipment-transfer-shipment-document-types
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/use-enhanced-inventory-power-bi-app-forecast-future-inventory

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/move-tables-fields-data-across-extensions-as-part-refactoring
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/overloaded-jsonobject-data-type-getvalue-method
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/post-cash-documents-projects-czech-localization
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-enhanced-analytics-projects
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-enhanced-analytics-purchasing
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-enhanced-excel-reports-sustainability
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-refreshed-demo-data-sustainability
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/validate-report-layouts-errors-as-admin
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/generate-csrd-preparation-report
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/migrate-record-links-notes-cloud-migration-tooling
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/new-contoso-coffee-demo-dataset-intrastat

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/access-report-request-metadata-word-layouts
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/add-unit-cost-subscription-lines
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/align-subscription-billing-standard-user-experience-terminology
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/allow-adjusting-factbox-pane-width
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/allowing-calculation-posting-vat-settlement-activity-code-italy
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/convert-simple-type-values-text-using-new-totext-method
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/create-subscription-contract-lines-manually
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/enhance-reports-pdf-post-processing-capabilities
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/generate-multiple-incoming-e-documents-multiple-attachments
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/hide-lines-zero-quantity-czech-document-reports

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/business-central-virtual-tables-fully-supported-dataverse
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/detect-invalid-cloud-migration-configurations-proactive-warnings
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/e-invoicing-nemhandel-denmark
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/improved-data-upgrade-troubleshooting-dynamic-gp-migration
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/make-use-static-runtime-metadata-excel-layouts
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/power-pages-support-via-business-central-virtual-tables-dataverse
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/use-al-language-extension-linux-preview
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/vat-posting-general-ledger-setup
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave1/smb/dynamics365-business-central/audit-business-central-operations-purview
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave1/smb/dynamics365-business-central/debug-system-application

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/filter-receipt-shipment-lines-quickly-find-documents-want-invoice
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/run-reimplementation-projects-using-cloud-migration-tool
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/use-subcontracting-capabilities-production-processes

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/track-items-concern-related-gas-emissions
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/use-e-documents-power-automate
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/view-sql-call-information-performance-profiles
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/add-description-2-field-various-pages-gain-more-insight
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/add-pictures-item-variants-differentiate-product-options
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/create-purchase-orders-drop-shipments
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/create-purchase-quotes-contacts

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/deferral-reporting-enhancements
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/define-sell-to-bill-to-customer-details-per-company-location
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/enable-taxonomy-elements-esrs-other-standards
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/export-reminders-finance-charges-as-peppol-files
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/give-more-instructions-agent-when-review-its-tasks
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/measure-all-gases-as-co2-equivalents-sustainability

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-peppol-a-nz-format-e-documents-australia-new-zealand
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-vat-return-report-vat-local-functional-currencies-czech-republic
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-zugferd-format-e-documents-germany
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/view-build-metadata-extension-management-page
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/work-multiline-strings-al
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/access-open-sourced-power-bi-apps
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/add-data-fields-report-layouts-using-word-add-in
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/adjust-width-copilot-help-page-scripting-panes

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/reopen-finished-production-orders
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/require-intrastat-classifications-documents
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/reschedule-production-orders-within-safety-lead-time
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/specify-default-sustainability-values-various-entities
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/track-rebill-quantity-changes-subscriptions
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/troubleshoot-clients-apps-add-ins-telemetry
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-new-continue-keyword-al-loops
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-new-properties-report-layout

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/capture-sustainability-data-general-journals
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/check-total-purchase-amounts-documents
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/define-allowed-languages-per-environment
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/extend-cardpageid-list-listpart-pages
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/extend-e-documents-features-using-new-interface
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/preview-pdf-attachments-directly-web-client
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/print-barcodes-production-orders
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/process-e-documents-two-steps

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave1/smb/dynamics365-business-central/correct-errors-service-invoices
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave1/smb/dynamics365-business-central/link-business-central-environments-power-platform-environments
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave2/smb/dynamics365-business-central/e-file-irs-1099-forms-without-integration
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave2/smb/dynamics365-business-central/get-list-manageable-environments-entra-apps
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave2/smb/dynamics365-business-central/use-e-documents-framework-spanish-version
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/add-support-multisubnetfailover
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/analyze-subscription-billing-data-power-bi-reports
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/automate-embedded-attachments-peppol
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/avoid-document-number-errors-when-post-project-journals
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/block-items-or-variants-production-output

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/customize-field-editability-ui
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/include-or-exclude-tables-cloud-migration
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/make-intercompany-transactions-across-business-central-environments

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/calculate-taxes-plastic-sugar
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/connect-ai-agents-admin-center-through-mcp-server
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/migrate-cloud-sql-database
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/set-default-language-documents-company-level
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/set-up-service-participants-company-information

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/create-multiple-fixed-asset-cards
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/understand-how-each-copilot-agent-capability-billed
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/use-drill-back-dynamic-dimension-names-power-bi-apps
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/assign-custom-collections-items-exported-shopify
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/calculate-excise-taxes

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/add-fields-related-tables-analysis-mode
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/embed-power-bi-content-web-client-new-page-type
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-b2b-router-as-service-provider-e-documents
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/use-continia-as-service-provider-e-documents

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/mock-outbound-httpclient-web-service-calls-during-testing

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/track-item-charges-across-value-chain-automation-scope-3
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/use-payables-agent-more-countries-regions
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/link-inbound-e-documents-purchase-invoices

  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-analysis-view-package
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-extend-exchange-rates
  - https://learn.microsoft.com/en-us/dynamics365/business-central/manage-indexes
  - https://learn.microsoft.com/en-us/dynamics365/business-central/qms-contoso-coffee-demo-data

## V224 — Quality demo availability

- Clarified that the quality management Install Demo Data action is online-only. On-premises availability of the separately described checklist remains to verify. Workbook and JSON match on 1,169 records.

  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/onboarding-welcome-banner
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/telemetry-webservices-access-key-trace
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/analyzers/appsourcecop-as0105

  - https://learn.microsoft.com/en-us/dynamics365/business-central/contoso-coffee/service/contoso-coffee-service-intro
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/database-missing-indexes
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/migrate-gp-validation
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/report-outage
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/telemetry-email-trace

  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-httpclient-mock-outbound-calls

  - https://support.microsoft.com/en-us/servicing/dynamics/business-central/update/2022/12/cumulative-update-43-for-microsoft-dynamics-365-business-central-april-19-on-premises-application-bu
  - https://support.microsoft.com/en-us/servicing/dynamics/business-central/update/2023/05/cumulative-update-48-for-microsoft-dynamics-365-business-central-april-19-on-premises-application-bu

  - https://support.microsoft.com/en-us/servicing/dynamics/business-central/update/2024/01/update-21-16-for-microsoft-dynamics-365-business-central-on-premises-2022-release-wave-2-application
  - https://support.microsoft.com/en-us/servicing/dynamics/business-central/update/2023/01/cumulative-update-44-for-microsoft-dynamics-365-business-central-april-19-on-premises-application-bu

  - https://totovic.com/2016/06/24/contacts-in-project-madeira-via-outlook-client/
  - https://www.kauffmann.nl/2014/08/28/nav-service-failed-to-start-http-could-not-register-url/
  - https://www.kauffmann.nl/2013/08/31/directions-emea-2013-calendar/
  - https://www.kauffmann.nl/2011/05/10/dutch-dynamics-community-event-may-19/
  - https://www.kauffmann.nl/2011/04/14/better-late-than-never-congratulations-to-mark-luc/

  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-test-explorer-vscode
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/achieve-greater-accuracy-manufacturing-costing
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/define-item-attributes-item-variants

## V225 — Manufacturing and developer guidance

- Updated manufacturing costing, Test Explorer environment restrictions and item variant attribute synchronization. Workbook and JSON match on 1,169 records.

  - https://learn.microsoft.com/en-us/dynamics365/business-central/localfunctionality/mexico/packing-slips-transfer-orders
  - https://learn.microsoft.com/en-us/dynamics365/business-central/payables-how-post-payments-refunds
  - https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-merge-duplicate-records
  - https://learn.microsoft.com/en-us/dynamics365/business-central/sales-suggest-sales-lines-with-copilot

  - https://learn.microsoft.com/en-us/dynamics365/business-central/localfunctionality/denmark/how-to-digital-vouchers-dk
  - https://learn.microsoft.com/en-us/dynamics365/business-central/localfunctionality/germany/how-to-set-up-and-export-sales-vat-advance-notifications

  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/telemetry-permission-changes-trace

  - https://support.microsoft.com/en-us/servicing/dynamics/business-central/update/2022/09/cumulative-update-40-for-microsoft-dynamics-365-business-central-april-19-on-premises-application-bu
  - https://support.microsoft.com/en-us/servicing/dynamics/business-central/update/2023/06/cumulative-update-49-for-microsoft-dynamics-365-business-central-april-19-on-premises-application-bu
  - https://support.microsoft.com/en-us/servicing/dynamics/business-central/update/2024/03/update-21-18-for-microsoft-dynamics-365-business-central-on-premises-2022-release-wave-2-application

  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/database/database-selectlatestversion-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-calcsums-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-delete-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-modify-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-next-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-setautocalcfields-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-markedonly-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/system/system-importstreamwithurlaccess-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/system/system-clearlasterror-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/system/system-getlasterrorcode-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/moduleinfo/moduleinfo-appversion-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/moduleinfo/moduleinfo-dataversion-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/text/text-padleft-method
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/text/text-padright-method

### Reviewed AL method references (11)

- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/fieldref/fieldref-calcfield-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-findfirst-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-findlast-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-get-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/record/record-modifyall-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/session/session-stopsession-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/httpclient/httpclient-timeout-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/httpresponsemessage/httpresponsemessage-httpstatuscode-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/system/system-getlasterrorcallstack-method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/system/system-getlasterrortext--method
- https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/dialog/dialog-update-method

### Reviewed historical business articles (6)

- https://msdynamicsworld.com/story/armanino-takes-precisionpoints-north-american-staff-distribution-new-partnership
- https://msdynamicsworld.com/story/microsoft-partners-no-more-sails-dynamics-branding
- https://msdynamicsworld.com/story/financial-reporting-update-microsoft-dynamics-erp-and-crm-find-new-home-productivity-and
- https://msdynamicsworld.com/story/microsoft-sees-commercial-cloud-strength-challenging-q2-2016-results
- https://msdynamicsworld.com/story/hitachi-solutions-america-hires-sales-marketing-ops-leader-microsoft
- https://msdynamicsworld.com/story/jet-reports-targit-partner-benelux-largest-microsoft-dynamics-bi-practice-region

## V223 — Feature detail corrections

- Updated Payables Agent country coverage, inbound e-document intercompany requirements and Scope 3 item charge calculation scope. Workbook and JSON match on 1,169 records.

## V222 — HTTP test availability

- Updated Mock outbound HttpClient web service calls during testing, marking cloud No, clarifying on-premises scope and linking Microsoft developer guidance. Workbook and JSON match on 1,169 records.

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/performance-gain-reducing-locks-database
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/use-actions-navigate-or-fix-errors-inline-validation-dialog
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave2/smb/dynamics365-business-central/manage-environment-updates-more-flexibly
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave2/smb/dynamics365-business-central/package-resources-extensions-access-al

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/add-more-fields-columns-personalizing-pages
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/synchronize-market-specific-prices-shopify
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave2/smb/dynamics365-business-central/use-enhanced-analysis-assist-copilot
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2026wave1/smb/dynamics365-business-central/approve-requisition-worksheets-item-journals

  - https://totovic.com/2016/04/17/project-madeira-tax-and-email-setup/
  - https://totovic.com/2016/03/17/what-about-fefo-and-costing/
  - https://totovic.com/2016/04/15/project-madeira-data-migration/
  - https://totovic.com/2016/03/25/navug-european-congress/
  - https://totovic.com/2016/04/01/microsoft-envision-the-final-countdown/
  - https://totovic.com/2016/11/30/modern-dev-experience-in-nav/
  - https://totovic.com/2014/12/30/2014-in-review/
  - https://totovic.com/2015/11/13/do-you-have-suggestions-for-better-nav/
  - https://totovic.com/2017/04/07/summit-emea-2017-navug-axug-crmug/
  - https://totovic.com/2016/12/20/new-development-tools-for-nav/
  - https://totovic.com/2017/01/15/my-2016-as-infographic/
  - https://totovic.com/2014/09/09/reservations-and-planningprojected-availability-calculation/

  - https://totovic.com/2016/04/26/posting-groups-in-project-madeira/
  - https://totovic.com/2015/05/03/ms-network-5-retrospection/
  - https://totovic.com/2015/05/21/posting-groups-feedback/
  - https://totovic.com/2015/06/12/how-to-upgrade-nav/
  - https://totovic.com/2015/09/02/new-dynamics-logos/
  - https://totovic.com/2015/12/24/a-merry-christmas-and-happy-new-year/
  - https://totovic.com/2015/12/07/new-azure-portal/
  - https://totovic.com/2016/02/02/what-is-microsoft-azure-stack/
  - https://totovic.com/2015/08/12/what-is-a-cloud-sure-step/
  - https://totovic.com/2015/10/28/my-ppts-from-directions-emea-and-na/
  - https://totovic.com/2016/02/16/registration-opened-for-directions-emea-2016/

  - https://totovic.com/2015/05/22/posting-groups-15-fa-purchase-posting/
  - https://totovic.com/2015/05/25/posting-groups-16-fa-depreciation-posting/
  - https://totovic.com/2015/05/26/posting-groups-17-fa-reclassification-journal-posting/
  - https://totovic.com/2015/05/27/posting-groups-18-fa-sales-posting/
  - https://totovic.com/2015/06/01/posting-groups-19-fa-sales-credit-memo-posting/
  - https://totovic.com/2015/06/03/posting-groups-20-fa-write-down-and-appreciation/
  - https://totovic.com/2015/06/05/posting-groups-21-fa-disposal-posting/
  - https://totovic.com/2015/06/08/posting-groups-22-item-purchase-for-job/
  - https://totovic.com/2015/06/12/posting-groups-24-job-wip-posting-2/
  - https://totovic.com/2015/12/27/my-2015-infograf/
  - https://totovic.com/2016/04/21/project-madeira-the-final-configuation/

  - https://totovic.com/2015/05/01/posting-groups-3-item-charges-purchase-posting/
  - https://totovic.com/2015/05/04/posting-groups-4-adjust-cost-item-entries-posting/
  - https://totovic.com/2015/05/05/posting-groups-5-manufacturing-posting/
  - https://totovic.com/2015/05/06/posting-groups-6-manufacturing-posting-std-cost-type/
  - https://totovic.com/2015/05/07/posting-groups-7-change-standard-cost/
  - https://totovic.com/2015/05/07/posting-groups-8-revaluation-posting/
  - https://totovic.com/2015/05/08/posting-groups-9-item-sale-posting-with-payment-method/
  - https://totovic.com/2015/05/10/posting-groups-10-item-returns-posting-sale-purchase/
  - https://totovic.com/2015/05/11/posting-groups-11-prepayments-posting/
  - https://totovic.com/2015/05/12/posting-groups-12-payment-posting/
  - https://totovic.com/2015/05/14/posting-groups-13-finance-charge-and-reminders/

  - https://totovic.com/2017/11/08/translation-in-extensions-in-nav-d365-tenerife/
  - https://totovic.com/2015/12/30/2015-in-review/
  - https://totovic.com/2016/06/13/microsoft-to-acquire-linkedin/
  - https://totovic.com/2016/04/25/project-madeira-and-power-bi/
  - https://totovic.com/2016/09/01/my-sessions-on-directions-na-and-emea/
  - https://totovic.com/2016/10/12/directions-emea-2017/
  - https://totovic.com/2016/06/27/new-extensions-for-project-madeira/
  - https://totovic.com/2016/06/29/invoices-in-project-madeira-via-outlook/
  - https://totovic.com/2016/06/30/advanced-scenario-with-project-madeira-and-outlook/
  - https://totovic.com/2015/06/18/posting-groups-25-job-wip-posting-3-cost-value/

  - https://totovic.com/2017/07/21/new-app-microsoft-invoicing/
  - https://totovic.com/2015/04/25/posting-groups-1-item-purchase-posting/
  - https://totovic.com/2015/04/27/posting-groups-2-item-sale-posting/
  - https://totovic.com/2016/02/15/posting-groups-in-service-management-in-nav/
  - https://totovic.com/2016/02/18/posting-groups-in-service-management-with-warranty/
  - https://totovic.com/2015/09/10/surface-pro-3-vs-ipad-pro/
  - https://totovic.com/2016/01/16/vms-in-new-azure-portal/
  - https://totovic.com/2015/01/21/project-management-is-a-boolean/
  - https://totovic.com/2016/10/22/my-presentations-from-directions-conferences/
  - https://waldo.be/2013/12/30/a-merry-christmas-and-a-brilliant-new-year/

  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2023wave2/smb/dynamics365-business-central/easily-integrate-generative-ai-al-solutions
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave1/smb/dynamics365-business-central/assemble-project
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/autofill-fields-copilot
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2025wave1/smb/dynamics365-business-central/combine-service-shipments-single-service-invoice

  - https://learn.microsoft.com/en-us/dynamics365/business-central/admin-optimize-text-search-language
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-tri-state-locking
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-using-access-modifiers
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/webservices/use-odata-batch
  - https://learn.microsoft.com/en-us/dynamics365/business-central/inventory-how-import-item-pictures
  - https://learn.microsoft.com/en-us/dynamics365/business-central/LocalFunctionality/Czech/how-to-setup-vat-date
  - https://learn.microsoft.com/en-us/dynamics365/business-central/localfunctionality/denmark/how-to-use-saft-audit-files-export
  - https://learn.microsoft.com/en-us/dynamics365/business-central/localfunctionality/norway/how-to-set-up-customers-for-ehf

## 2026-12-13 — Manual source review

- 26 canonical content reviews completed toward the target of 2,500. Pending: 10,849 content reviews, 0 first readings and 0 access retries.
- Reviewed partner localization rollout notes against the BC 22 regional expansion entry. No catalog changes.

## V221 — Microsoft Copilot chat

- Updated the BC 29.0 Copilot chat record with official documentation, public preview status, and read-only data access details. No general availability date is confirmed.
- [Workbook](Business_Central_Updates_V221.xlsx) and JSON match on 1,169 records. One canonical review completed. Pending: 10,875 content reviews, zero first readings and zero access retries.

## 2026-12-12 — Scheduled source review

- Completed three canonical content reviews. The three redirect aliases were excluded. No catalog changes.
- Pending: 0 first readings and 10,876 content reviews, plus 0 access retries.

## V220 — Microsoft release evidence

- Added one record with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V220.xlsx) and JSON match across 1,169 records.
- Completed four additional canonical reviews. This brings the manual batch to 14 of 2,000 since V215.
- Pending: 0 first readings and 10,879 evidence reviews, plus 0 access retries. Four redirects were excluded from the count. The three localization reviews found coverage in the existing BC 22.3 regional expansion record.

## V219 — Microsoft release evidence

- Added one record with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V219.xlsx) and JSON match across 1,168 records.
- Completed one additional canonical review. This brings the manual batch to 10 of 2,000 since V215.
- Pending: 0 first readings and 10,883 evidence reviews, plus 0 access retries. One redirect was excluded from the count. The canonical destination was reviewed and recorded.

## V218 — Microsoft release evidence

- Updated two records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V218.xlsx) and JSON match across 1,167 records.
- Completed two additional canonical reviews. This brings the manual batch to 9 of 2,000 since V215.
- Pending: 0 first readings and 10,884 evidence reviews, plus 0 access retries. Two redirects were excluded from the count. The two canonical destinations were reviewed and recorded.

## V217 — Microsoft release evidence

- Added three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V217.xlsx) and JSON match across 1,167 records.
- Completed three additional canonical reviews. This brings the manual batch to 7 of 2,000 since V215.
- Pending: 0 first readings and 10,886 evidence reviews, plus 0 access retries. Three redirects were excluded from the count. The three canonical destinations were reviewed and recorded.

## V216 — Microsoft release evidence

- Added two records and updated two with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V216.xlsx) and JSON match across 1,164 records.
- Completed four additional canonical reviews. This brings the manual batch to 4 of 2,000 since V215.
- Pending: 0 first readings and 10,889 evidence reviews, plus 0 access retries. Four redirects were excluded from the count. The four canonical destinations were reviewed and recorded.

## V215 — Microsoft release evidence

- Added three records and updated one with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V215.xlsx) and JSON match across 1,162 records.
- Completed four additional canonical reviews. This brings the manual batch to 148 of 5,000.
- Pending: 0 first readings and 10,893 evidence reviews, plus 0 access retries. Four redirects were excluded from the count. The four canonical destinations were reviewed and recorded.

## V214 — Microsoft release evidence

- Added two records and updated one with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V214.xlsx) and JSON match across 1,159 records.
- Completed three additional canonical reviews. This brings the manual batch to 144 of 5,000.
- Pending: 0 first readings and 10,897 evidence reviews, plus 0 access retries. Three redirects were excluded from the count. The three canonical destinations were reviewed and recorded.

## V213 — Microsoft release evidence

- Added one record and updated one with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V213.xlsx) and JSON match across 1,157 records.
- Completed two additional canonical reviews. This brings the manual batch to 141 of 5,000.
- Pending: 0 first readings and 10,900 evidence reviews, plus 0 access retries. Two redirects were excluded from the count. The two canonical destinations were reviewed and recorded. DataTransfer remains pending: current documentation discusses both upgrade and install, while the BC 22 release note describes the install scenario separately.

## V212 — Microsoft release evidence

- Added four records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V212.xlsx) and JSON match across 1,156 records.
- Completed four additional canonical reviews. This brings the manual batch to 139 of 5,000.
- Pending: 0 first readings and 10,902 evidence reviews, plus 0 access retries. Four redirects were excluded from the count. The four canonical destinations were reviewed and recorded. The DataTransfer install-code note remains pending reconciliation with the BC 21 upgrade-code record.

## V211 — Microsoft release evidence

- Added one record and updated two with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V211.xlsx) and JSON match across 1,152 records.
- Completed three additional canonical reviews. This brings the manual batch to 135 of 5,000.
- Pending: 0 first readings and 10,906 evidence reviews, plus 0 access retries. Three redirects were excluded from the count. The three canonical destinations were reviewed and recorded.

## V210 — Microsoft release evidence

- Added one record and updated four with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V210.xlsx) and JSON match across 1,151 records.
- Completed five additional canonical reviews. This brings the manual batch to 132 of 5,000.
- Pending: 0 first readings and 10,909 evidence reviews, plus 0 access retries. Five redirects were excluded from the count. The five canonical destinations were reviewed and recorded.

## V209 — Microsoft release evidence

- Added five records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V209.xlsx) and JSON match across 1,150 records.
- Completed five additional canonical reviews. This brings the manual batch to 127 of 5,000.
- Pending: 0 first readings and 10,914 evidence reviews, plus 0 access retries. Five redirects were excluded from the count. The five canonical destinations were reviewed and recorded.

## V208 — Microsoft release evidence

- Added five records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V208.xlsx) and JSON match across 1,145 records.
- Completed five additional canonical reviews. This brings the manual batch to 122 of 5,000.
- Pending: 0 first readings and 10,919 evidence reviews, plus 0 access retries. Five redirects were excluded from the count. The five canonical destinations were reviewed and recorded.

## V207 — Microsoft release evidence

- Updated two records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V207.xlsx) and JSON match across 1,140 records.
- Completed two additional canonical reviews. This brings the manual batch to 117 of 5,000.
- Pending: 0 first readings and 10,924 evidence reviews, plus 0 access retries. Two redirects were excluded from the count. The two canonical destinations were reviewed and recorded.

## V206 — Microsoft release evidence

- Updated five records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V206.xlsx) and JSON match across 1,140 records.
- Completed five additional canonical reviews. This brings the manual batch to 115 of 5,000.
- Pending: 0 first readings and 10,926 evidence reviews, plus 0 access retries. Five redirects were excluded from the count. The five canonical destinations were reviewed and recorded.

## V205 — Microsoft release evidence

- Updated five records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V205.xlsx) and JSON match across 1,140 records.
- Completed five additional canonical reviews. This brings the manual batch to 110 of 5,000.
- Pending: 0 first readings and 10,931 evidence reviews, plus 0 access retries. Five redirects were excluded from the count. The five canonical destinations were reviewed and recorded.

## V204 — Microsoft release evidence

- Updated five records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V204.xlsx) and JSON match across 1,140 records.
- Completed five additional canonical reviews. This brings the manual batch to 105 of 5,000.
- Pending: 0 first readings and 10,936 evidence reviews, plus 0 access retries. Five redirects were excluded from the count. The five canonical destinations were reviewed and recorded.

## V203 — Microsoft release evidence

- Added one record and updated one with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V203.xlsx) and JSON match across 1,140 records.
- Completed two additional canonical reviews. This brings the manual batch to 100 of 5,000.
- Pending: 0 first readings and 10,941 evidence reviews, plus 0 access retries. Two redirects were excluded from the count. The three canonical destinations were reviewed and recorded.

## V202 — Microsoft release evidence

- Added two records and updated one with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V202.xlsx) and JSON match across 1,139 records.
- Completed three additional canonical reviews. This brings the manual batch to 98 of 5,000.
- Pending: 0 first readings and 10,943 evidence reviews, plus 0 access retries. Three redirects were excluded from the count. The three canonical destinations were reviewed and recorded.

## V201 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V201.xlsx) and JSON match across 1,137 records.
- Completed three additional canonical reviews. This brings the manual batch to 95 of 5,000.
- Pending: 0 first readings and 10,946 evidence reviews, plus 0 access retries. Three redirects were excluded from the count. The three canonical destinations were reviewed and recorded.

## V200 — Microsoft release evidence

- Added two records and updated one with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V200.xlsx) and JSON match across 1,137 records.
- Completed three additional canonical reviews. This brings the manual batch to 92 of 5,000.
- Pending: 0 first readings and 10,949 evidence reviews, plus 0 access retries. The exact BC 21 minor for restoring deleted environments remains unverified. The catalog retains 21.0 as the major-release fallback.

## V199 — Microsoft release evidence

- Added three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V199.xlsx) and JSON match across 1,135 records.
- Completed three additional canonical reviews. This brings the manual batch to 89 of 5,000.
- Pending: 0 first readings and 10,952 evidence reviews, plus 0 access retries. The exact BC 21 minor for restoring deleted environments remains unverified. The catalog retains 21.0 as the major-release fallback.

## V198 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V198.xlsx) and JSON match across 1,132 records.
- Completed three additional canonical reviews. This brings the manual batch to 86 of 5,000.
- Pending: 0 first readings and 10,955 evidence reviews, plus 0 access retries. The exact BC 21 minor for restoring deleted environments remains unverified. The catalog retains 21.0 as the major-release fallback.

## V197 — Microsoft release evidence

- Added four records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V197.xlsx) and JSON match across 1,132 records.
- Completed three additional canonical reviews. This brings the manual batch to 83 of 5,000.
- Pending: 0 first readings and 10,958 evidence reviews, plus 0 access retries. The exact BC 21 minor for restoring deleted environments remains unverified. The catalog retains 21.0 as the major-release fallback.

## V196 — Microsoft release evidence

- Updated four records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V196.xlsx) and JSON match across 1,128 records.
- Completed four additional canonical reviews. This brings the manual batch to 80 of 5,000.
- Pending: 0 first readings and 10,961 evidence reviews, plus 0 access retries. The exact BC 21 minor for restoring deleted environments remains unverified. The catalog retains 21.0 as the major-release fallback.

## V195 — Microsoft release evidence

- Updated four records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V195.xlsx) and JSON match across 1,128 records.
- Completed four additional canonical reviews. This brings the manual batch to 76 of 5,000.
- Pending: 0 first readings and 10,965 evidence reviews, plus 0 access retries. The exact BC 21 minor for restoring deleted environments remains unverified. The catalog retains 21.0 as the major-release fallback.

## V194 — Microsoft release evidence

- Updated four records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V194.xlsx) and JSON match across 1,128 records.
- Completed four additional canonical reviews. This brings the manual batch to 72 of 5,000.
- Pending: 0 first readings and 10,969 evidence reviews, plus 0 access retries. The exact BC 21 minor for restoring deleted environments remains unverified. The catalog retains 21.0 as the major-release fallback.

## V193 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V193.xlsx) and JSON match across 1,128 records.
- Completed three additional canonical reviews. This brings the manual batch to 68 of 5,000.
- Pending: 0 first readings and 10,973 evidence reviews, plus 0 access retries. The exact BC 21 minor for restoring deleted environments remains unverified. The catalog retains 21.0 as the major-release fallback.

## V192 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V192.xlsx) and JSON match across 1,128 records.
- Completed three additional canonical reviews. This brings the manual batch to 65 of 5,000.
- Pending: 0 first readings and 10,976 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V191 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V191.xlsx) and JSON match across 1,128 records.
- Completed three additional canonical reviews. This brings the manual batch to 62 of 5,000.
- Pending: 0 first readings and 10,979 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V190 — Microsoft release evidence

- Added one feature and updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V190.xlsx) and JSON match across 1,128 records.
- Completed four additional canonical reviews. This brings the manual batch to 59 of 5,000.
- Pending: 0 first readings and 10,982 evidence reviews, plus 0 access retries. One legacy redirect to the new canonical entry was excluded from the count.

## V189 — Microsoft release evidence

- Updated two records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V189.xlsx) and JSON match across 1,127 records.
- Completed two additional canonical reviews. This brings the manual batch to 55 of 5,000.
- Pending: 0 first readings and 10,986 evidence reviews, plus 0 access retries. The BC 20 article confirms the redesigned forecast interface. The original minor for variant-level entries and the timing of the earlier posting preview reference remain open.

## V188 — Microsoft release evidence

- Added one feature and updated two records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V188.xlsx) and JSON match across 1,127 records.
- Completed three additional canonical reviews. This brings the manual batch to 53 of 5,000.
- Pending: 0 first readings and 10,988 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V187 — Microsoft release evidence

- Updated four records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V187.xlsx) and JSON match across 1,126 records.
- Completed four additional canonical reviews. This brings the manual batch to 50 of 5,000.
- Pending: 0 first readings and 10,991 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V186 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V186.xlsx) and JSON match across 1,126 records.
- Completed three additional canonical reviews. This brings the manual batch to 46 of 5,000.
- Pending: 0 first readings and 10,995 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V185 — Microsoft release evidence

- Added two features and updated one record with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V185.xlsx) and JSON match across 1,126 records.
- Completed three additional canonical reviews. This brings the manual batch to 43 of 5,000.
- Pending: 0 first readings and 10,998 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V184 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V184.xlsx) and JSON match across 1,124 records.
- Completed three additional canonical reviews. This brings the manual batch to 40 of 5,000.
- Pending: 0 first readings and 11,001 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V183 — Microsoft release evidence

- Added one feature and updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V183.xlsx) and JSON match across 1,124 records.
- Completed four additional canonical reviews. This brings the manual batch to 37 of 5,000.
- Pending: 0 first readings and 11,004 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V182 — Microsoft release evidence

- Added one feature and updated one record with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V182.xlsx) and JSON match across 1,123 records.
- Completed two additional canonical reviews. This brings the manual batch to 33 of 5,000.
- Pending: 0 first readings and 11,008 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V181 — Microsoft release evidence

- Updated two records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V181.xlsx) and JSON match across 1,122 records.
- Completed two additional canonical reviews. This brings the manual batch to 31 of 5,000.
- Pending: 0 first readings and 11,010 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V180 — Microsoft release evidence

- Updated four records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V180.xlsx) and JSON match across 1,122 records.
- Completed four additional canonical reviews. This brings the manual batch to 29 of 5,000.
- Pending: 0 first readings and 11,012 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V179 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V179.xlsx) and JSON match across 1,122 records.
- Completed three additional canonical reviews. This brings the manual batch to 25 of 5,000.
- Pending: 0 first readings and 11,016 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V178 — Microsoft release evidence

- Added one record and updated one with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V178.xlsx) and JSON match across 1,122 records.
- Completed two additional canonical content reviews. Cumulative manual batch progress is 22 of 5,000.
- Pending: 0 first readings and 11,019 evidence reviews, plus 0 access retries.

## V177 — Microsoft release evidence

- Added two records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V177.xlsx) and JSON match across 1,121 records.
- Completed two additional canonical content reviews. Cumulative manual batch progress is 20 of 5,000.
- Pending: 0 first readings and 11,021 evidence reviews, plus 0 access retries.

## V176 — Microsoft release evidence

- Added three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V176.xlsx) and JSON match across 1,119 records.
- Completed three additional canonical content reviews. Cumulative manual batch progress is 18 of 5,000.
- Pending: 0 first readings and 11,023 evidence reviews, plus 0 access retries.

## V175 — Microsoft release evidence

- Added one record and updated one with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V175.xlsx) and JSON match across 1,116 records.
- Completed two additional canonical content reviews. Cumulative manual batch progress is 15 of 5,000.
- Pending: 0 first readings and 11,026 evidence reviews, plus 0 access retries.

## V174 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V174.xlsx) and JSON match across 1,115 records.
- Completed three additional canonical reviews. This brings the manual batch to 13 of 5,000.
- Pending: 0 first readings and 11,028 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V173 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V173.xlsx) and JSON match across 1,115 records.
- Completed three additional canonical reviews. This brings the manual batch to 10 of 5,000.
- Pending: 0 first readings and 11,031 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V172 — Microsoft release evidence

- Added one record and updated two with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V172.xlsx) and JSON match across 1,115 records.
- Completed three additional canonical content reviews. Cumulative manual batch progress is 7 of 5,000, including the four completed in V171.
- Pending: 0 first readings and 11,034 evidence reviews, plus 0 access retries.

## V171 — Microsoft release evidence

- Updated four records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V171.xlsx) and JSON match across 1,114 records.
- Completed four canonical content reviews. The remaining sources require further comparison with the catalog.
- Pending: 0 first readings and 11,037 evidence reviews, plus 0 access retries. The 19.0 item-variant forecast article remains pending reconciliation with the BC 20.0 entry.

## V170 — Microsoft release evidence

- Added one record and updated two with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V170.xlsx) and JSON match across 1,114 records.
- Completed three canonical content reviews. Two feed URLs returned HTTP 403 on their second attempt and were archived separately. The remaining sources require further comparison with the catalog.
- Pending: 0 first readings and 11,041 evidence reviews, plus 0 access retries.

## V169 — Microsoft release evidence

- Added one record and updated two with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V169.xlsx) and JSON match across 1,113 records.
- Completed three canonical content reviews. The remaining sources require further comparison with the catalog.
- Pending: 0 first readings and 11,044 evidence reviews, plus 2 access retries.

## V168 — Microsoft release evidence

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V168.xlsx) and JSON match across 1,112 records.
- Completed three canonical content reviews. The remaining sources require further comparison with the catalog.
- Pending: 0 first readings and 11,047 evidence reviews, plus 2 access retries.

## V167 — Microsoft release evidence and access review

- Updated three records with feature-specific Microsoft release notes. [Workbook](archive/Business_Central_Updates_V167.xlsx) and JSON match across 1,112 records.
- Completed three canonical content reviews. Attempted 424 first or second fetches separately. 195 URLs failed their second attempt and were archived as dead. 115 previously inaccessible URLs moved to evidence review.
- Retrieved both queued Microsoft overview PDFs and extracted their text. Pending: 0 first readings and 11,050 evidence reviews, plus 2 access retries. Reuse `.work/access-dec8-queue.jsonl` for newly retrieved evidence. If a target is inaccessible, continue with approved alternative documentation.

## Canonical queue cleanup — 2026-12-08

- Resolved 3,906 redundant queued entries using saved redirect targets, identical article-body hashes, or identical registered index article and official-reference targets. The canonical review remains pending when the retained target was still queued. These closures are excluded from the new content review count.
- Consolidated 234 additional redirects into 117 pending Microsoft Learn destinations, for a net reduction of 117 entries.
- Current queue after both passes: 10,940 (116 first readings and 10,824 evidence reviews), plus 310 access retries.
- Queue after the first pass: 11,057 (116 first readings and 10,941 evidence reviews), plus 310 access retries. Keep processing canonical evidence to reach the requested 10,000 pending URLs.

## Resume here — 2026-12-08

- **V166.** [Workbook](archive/Business_Central_Updates_V166.xlsx) and JSON match across 1,112 records. Added two direct cloud migration paths from the 2020 release wave 2 plan. BC 16.x is the target environment version, not the release of the migration capability.
- **Queue.** Two canonical Microsoft articles fully reviewed and two legacy redirects resolved separately. Pending: 116 first readings and 14,847 detailed reviews, plus 310 eligible retries. Continue the detailed comparison of the early Microsoft release plans.

## Resume here — 2026-12-08

- **V165.** [Workbook](archive/Business_Central_Updates_V165.xlsx) and JSON match across 1,110 records. Added one BC 17.0 improvement and updated two existing records with primary Microsoft evidence.
- **Queue.** Two canonical Microsoft articles and 33 NAV discussions reviewed. Two legacy redirects resolved separately. Pending: 116 first readings and 14,849 detailed reviews, plus 310 eligible retries. Continue reviewing the queue. Delete Extension Data remains queued because its release-plan date and the catalog version require reconciliation.

## 5,000-URL review batch — 2026-12-08

- Completed 5,000 distinct canonical reviews: 4,557 source indexes checked against the canonical register and catalog citations, 273 pre-BC13 NAV articles, and 170 NAV forum threads. Used saved link inventories or article bodies. Identical index target sets, redirects, and incomplete articles were excluded.
- Review of an index covers its own links. Linked articles retain their existing review states and count separately when completed.
- The batch did not warrant catalog changes. Excel and JSON agree on 1,109 V164 features.
- Pending: 116 first readings and 14,884 evidence reviews, plus 310 eligible retries.

## 2,000-URL review batch — 2026-12-08

- Completed 2,000 distinct canonical reviews using saved article bodies and a structured comparison with V164. Kept pages with release indicators, possible catalog matches, and incomplete evidence in the queue.
- 1,006 · Community walkthrough of existing behavior with no versioned change evidence.
- 986 · Microsoft Learn reference or procedure with no versioned change evidence.
- 8 · Trade publication story outside Business Central scope.
- No catalog change was warranted by this batch. V164 Excel and JSON agree on 1,109 features.
- Pending: 116 first readings and 19,884 evidence reviews, plus 310 eligible retries.

## 884-URL review batch — 2026-12-08

- Completed 884 distinct canonical Microsoft Learn references from saved article bodies, compared with V164 catalog sources and titles. Recorded the scope and outcome for each URL.
- 157 · AL analyzer or compiler diagnostic reference with no documented release change.
- 244 · AL reference documented at runtime 1.0, before Business Central 13.
- 483 · REST API reference with no documented Business Central release change.
- Left pages with release or lifecycle signals, possible feature matches, partial evidence, duplicates, redirects, and access errors outside this batch.
- V164 remains current and Excel and JSON match on 1,109 features. Pending: 116 first readings and 21,884 evidence reviews, plus 310 eligible retries.

## 500-URL review batch — 2026-12-08

- Completed 500 distinct canonical reviews across the batch. V164 recorded the first three feature-specific release-plan reviews. This checkpoint adds 497 Microsoft Learn object references compared against the catalog from saved full-text extracts.
- The 497 object references supplied no scoped release-change evidence for a catalog update. References with lifecycle indicators or catalog candidates remain queued for deeper comparison.
- V164 remains current. Excel and JSON match on 1,109 features. Pending: 116 first readings and 22,768 evidence reviews, plus 310 eligible retries.

## Resume here — 2026-12-08

- **V164.** [Workbook](archive/Business_Central_Updates_V164.xlsx) and JSON match across 1,109 records. Updated three existing BC 17 records with feature-specific Microsoft release evidence.
- **Queue.** Three canonical Microsoft articles fully reviewed and three legacy redirects resolved separately. Pending: 116 first readings and 23,265 detailed reviews, plus 310 eligible retries. Continue reviewing the queue. Delete Extension Data remains queued because its release-plan date and the catalog version require reconciliation.

## Resume here — 2026-12-08

- **V163.** [Workbook](archive/Business_Central_Updates_V163.xlsx) and JSON match across 1,109 records. Added two BC 17.0 features and updated two existing records with official release evidence.
- **Queue.** Four canonical Microsoft articles fully reviewed and four legacy redirects resolved separately. Pending: 116 first readings and 23,268 detailed reviews, plus 310 eligible retries. Continue the detailed comparison of the early Microsoft release plans.

## Resume here — 2026-12-08

- **V162.** [Workbook](archive/Business_Central_Updates_V162.xlsx) and JSON match across 1,107 records. Added three BC 16.0 enhancements and updated three existing records with primary Microsoft evidence.
- **Queue.** Six canonical Microsoft articles fully reviewed and six legacy redirects resolved separately. Pending: 116 first readings and 23,272 detailed reviews, plus 310 eligible retries. Continue the detailed comparison of the early Microsoft release plans.

## Resume here — 2026-12-08

- **V161.** [Workbook](archive/Business_Central_Updates_V161.xlsx) and JSON match across 1,104 records. Added one BC 16.0 feature and updated three existing records with official release evidence.
- **Queue.** Four canonical Microsoft articles fully reviewed and four legacy redirects resolved separately. Pending: 116 first readings and 23,278 detailed reviews, plus 310 eligible retries. Continue the detailed comparison of the early Microsoft release plans.

## V160 — Minor release convention

- [Workbook](archive/Business_Central_Updates_V160.xlsx) and JSON match across 1,103 records. Assigned major.0 to 31 entries without a documented minor. Verify the exact minor when evidence becomes available.

## Resume here — 2026-12-07

- **V159.** [Workbook](archive/Business_Central_Updates_V159.xlsx) and JSON match across 1,103 records. Added four BC 16.0 enhancements and updated Cancel sessions with its official release evidence.
- **Queue.** Five canonical Microsoft articles fully reviewed and five legacy redirects resolved separately. Pending: 116 first readings and 23,282 detailed reviews, plus 310 eligible retries. Continue the detailed comparison of the early Microsoft release plans.

## Resume here — 2026-12-06

- **V158.** [Workbook](archive/Business_Central_Updates_V158.xlsx) and JSON match across 1,099 records. Added three client enhancements and updated Company Hub with its official release evidence.
- **Queue.** Four canonical Microsoft articles fully reviewed and four legacy redirects resolved separately. Pending: 116 first readings and 23,287 detailed reviews, plus 310 eligible retries. Continue the detailed comparison of the early Microsoft release plans.

## Resume here — 2026-12-05

- **V157.** [Workbook](archive/Business_Central_Updates_V157.xlsx) and JSON match across 1,096 records. Added four BC 16.0 enhancements.
- **Queue.** Four canonical Microsoft articles fully reviewed and four legacy redirects resolved separately. Pending: 116 first readings and 23,291 detailed reviews, plus 310 eligible retries. Continue the detailed comparison of the early Microsoft release plans.

## V156 — English workbook headers

- [Current workbook](archive/Business_Central_Updates_V156.xlsx) and JSON match across 1,092 records. Standardized the English column headers in both worksheets and archived V155 unchanged.

## Resume here (2026-12-04)

- **Current catalog V155.** [Workbook](archive/Business_Central_Updates_V155.xlsx) and [JSON](Business_Central_Updates.json) match across 1,092 records and 17 fields. The BC 28.2 cloud reimplementation preview now links the Microsoft Learn guide and describes its supported migration scope. Archived [V154](archive/Business_Central_Updates_V154.xlsx) byte-for-byte.
- **Source queue.** Completed one feature-evidence review in V155. Pending are 116 first readings and 23,295 detailed reviews, with 310 eligible access retries.
- **Pending research.** Resume detailed comparisons of queued article bodies, beginning with the remaining early Microsoft release plans.

## Queued URL review — 2026-12-03

- Completed 476 distinct content reviews from saved extracts. The pages concern pre-Business Central Dynamics NAV material or servicing for earlier NAV releases. Resolved 164 additional redirects to previously reviewed pages.
- Queue after the batch: 23,415 pending (116 unopened and 23,299 awaiting detailed review), plus 310 access retries. Continue detailed comparisons from the existing queue. No catalog changes in this batch.

## Resume here — 2026-12-03

- **Current catalog V153.** [Workbook](archive/Business_Central_Updates_V153.xlsx) and [JSON](Business_Central_Updates.json) match across 1,092 records. Added five BC 17.0 and BC 18.0 entries. Archived [V152](archive/Business_Central_Updates_V152.xlsx) byte-for-byte.
- **Source queue.** Screened 3,402 distinct contents from 5,167 eligible new queued URLs. Completed five feature-specific page reviews and recorded 270 access failures. The remaining queue includes previously screened content still awaiting detailed comparison. Local extracts are in `.work/read-additional10000-2026-12-03.jsonl` and `.work/read-additional10000-support-2026-12-03.jsonl`.
- **Pending research.** Continue detailed comparisons and use approved discovery when the relevant existing queue is exhausted. V153 builds on the unmerged V152 commit.

## V152 handoff — 2026-12-03

- **Current catalog V152.** [Workbook](archive/Business_Central_Updates_V152.xlsx) and [JSON](Business_Central_Updates.json) match across 1,087 records. Added three documented removals and archived [V151](archive/Business_Central_Updates_V151.xlsx) byte-for-byte.
- **Source queue.** Screened 5,016 distinct page contents from 7,084 queued requests, including 0 substantive public excerpts. Completed one canonical article review and a partial review of the shared application deprecation page. Recorded 151 access failures. Local extracts are in `.work/read-additional5000-2026-12-03.jsonl`.
- **Pending research.** Continue the detailed comparisons of screened content, the remaining application deprecations, and exact servicing-build evidence for May 2019. On-premises availability for the new records uses the configured default where the sources do not specify it.

## V151 handoff — 2026-12-03

- **Current catalog V151.** [Workbook](archive/Business_Central_Updates_V151.xlsx) and [JSON](Business_Central_Updates.json) match across 1,084 records. Added Auto paste for Business Central 29 online in preview, with the Microsoft Learn section and Yun Zhu walkthrough. The exact minor version is unspecified. Archived [V150](archive/Business_Central_Updates_V150.xlsx) byte-for-byte.

## V150 handoff — 2026-12-03

- **Current catalog V150.** [Workbook](archive/Business_Central_Updates_V150.xlsx) and [JSON](Business_Central_Updates.json) match across 1,083 records. Linked three existing BC 14.0 entries to specific Microsoft Learn sections and aligned their areas with the descriptions. Archived [V149](archive/Business_Central_Updates_V149.xlsx) byte-for-byte.
- **Pending research.** The May 2019 servicing build remains unconfirmed. Continue the shared April 2019 release-note review.

## V149 handoff — 2026-12-02

- **Current catalog V149.** [Workbook](archive/Business_Central_Updates_V149.xlsx) and [JSON](Business_Central_Updates.json) match across 1,083 records. Added Copy Item in BC 14 for May 2019. Microsoft lists cloud and on-premises availability. The exact servicing version remains unconfirmed. Archived [V148](archive/Business_Central_Updates_V148.xlsx) byte-for-byte.
- **Pending research.** Continue exact May servicing-build verification. V149 builds on V148.

## V148 handoff — 2026-12-01

- **Current catalog V148.** [Workbook](archive/Business_Central_Updates_V148.xlsx) and [JSON](Business_Central_Updates.json) match across 1,082 records. Cataloged four Business Central 14 enhancements listed for May 2019. The exact servicing version is unconfirmed. Archived [V147](archive/Business_Central_Updates_V147.xlsx) byte-for-byte.
- **Pending research.** Verify exact May 2019 builds and continue the remaining entries in the queued Application enhancements page.

## V147 handoff — 2026-11-30

- **Current catalog V147.** [Workbook](archive/Business_Central_Updates_V147.xlsx) and [JSON](Business_Central_Updates.json) match across 1,078 records. Added three BC 14.0 enhancements for remittance advice, posting account visibility, and Quick Entry. Archived [V146](archive/Business_Central_Updates_V146.xlsx) byte-for-byte.
- **Pending research.** Verify the May 2019 servicing version for transfer order lines, blocked-item returns, configurable rounding, and configuration-package shortcut dimensions.

## V146 handoff — 2026-11-29

- **Current catalog V146.** [Workbook](archive/Business_Central_Updates_V146.xlsx) and [JSON](Business_Central_Updates.json) match for all 1,075 records. Removed seven verified bug-fix or regression-only entries, including the two proposed in V145. Archived [V145](archive/Business_Central_Updates_V145.xlsx) byte-for-byte.
- **Pending audit.** Follow the bug-fix exclusion in AGENTS.md. Continue checking less explicit catalog entries against their source wording before classifying them.

## V145 handoff — 2026-11-29

- **Current catalog V145.** [Workbook](archive/Business_Central_Updates_V145.xlsx) and [JSON](Business_Central_Updates.json) match across 1,082 records. Cataloged the BC 13.13 codeunit label translation and saved-view filter group platform improvements. Archived [V144](archive/Business_Central_Updates_V144.xlsx) byte-for-byte.
- **Source queue.** Brought in the previously published second-access results. Recovered URLs return to review. Archived failures are skipped. Continue the remaining evidence in the BC 13.13 CU 13 notes.

## V144 handoff — 2026-11-28

- **Current catalog V144.** [Workbook](archive/Business_Central_Updates_V144.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Completed the On-premises defaults for 755 records. Set 17 additional online-specific features to No and assigned Yes by catalog convention to the remaining 738. Archived [V143](archive/Business_Central_Updates_V143.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V143 handoff — 2026-11-28

- **Current catalog V143.** [Workbook](archive/Business_Central_Updates_V143.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Verified 42 cloud-only availability values for built-in Copilot and Business Central agents. The wider availability audit remains open. Archived [V142](archive/Business_Central_Updates_V142.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V142 handoff — 2026-11-28

- **Current catalog V142.** [Workbook](archive/Business_Central_Updates_V142.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Verified four on-premises values against exact Microsoft passages. The wider availability audit remains open. Archived [V141](archive/Business_Central_Updates_V141.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V141 handoff — 2026-11-28

- **Current catalog V141.** [Workbook](archive/Business_Central_Updates_V141.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Set Sustainability Management as the Product Area for fixed-asset carbon footprint tracking, with Fixed Assets as the Functional Area. Archived [V140](archive/Business_Central_Updates_V140.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V140 handoff — 2026-11-28

- **Current catalog V140.** [Workbook](archive/Business_Central_Updates_V140.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Reclassified the 35 Sustainability Management and one Cash Management product entries into product capabilities and business processes. Archived [V139](archive/Business_Central_Updates_V139.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V139 handoff — 2026-11-28

- **Current catalog V139.** [Workbook](archive/Business_Central_Updates_V139.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Classified the invoice line filter as User experience / Supply chain management per user direction. Archived [V138](archive/Business_Central_Updates_V138.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V138 handoff — 2026-11-28

- **Current catalog V138.** [Workbook](archive/Business_Central_Updates_V138.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Reviewed the Supply chain management cohort and corrected five functional areas using the linked Microsoft references. Archived [V137](archive/Business_Central_Updates_V137.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V137 handoff — 2026-11-28

- **Current catalog V137.** [Workbook](archive/Business_Central_Updates_V137.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Set the Product Area to Service and platform for AL system symbols included with Business Central Server, as confirmed by the user. The functional area is empty. Archived [V136](archive/Business_Central_Updates_V136.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V136 handoff — 2026-11-28

- **Current catalog V136.** [Workbook](archive/Business_Central_Updates_V136.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Aligned six records using linked Microsoft sources and catalog conventions for development, migration, geographic availability, and platform limits. Archived [V135](archive/Business_Central_Updates_V135.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V135 handoff — 2026-11-28

- **Current catalog V135.** [Workbook](archive/Business_Central_Updates_V135.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Set the Functional Area to User Interface for legacy user personalization and profile configuration, as confirmed by the user. Archived [V134](archive/Business_Central_Updates_V134.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V134 handoff — 2026-11-28

- **Current catalog V134.** [Workbook](archive/Business_Central_Updates_V134.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Aligned five areas using the linked sources and established catalog conventions for configuration packages, user interface changes, collections and AL tooling. Archived [V133](archive/Business_Central_Updates_V133.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V133 handoff — 2026-11-28

- **Current catalog V133.** [Workbook](archive/Business_Central_Updates_V133.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Set the Functional Area to Finance for item descriptions and customer and vendor names in ledger entries, as confirmed by the user. Archived [V132](archive/Business_Central_Updates_V132.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V132 handoff — 2026-11-28

- **Current catalog V132.** [Workbook](archive/Business_Central_Updates_V132.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Set the Functional Area to Administration for Excel import previews in configuration packages, as confirmed by the user. Archived [V131](archive/Business_Central_Updates_V131.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V131 handoff — 2026-11-28

- **Current catalog V131.** [Workbook](archive/Business_Central_Updates_V131.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Set the Functional Area to Administration for RapidStart configuration package errors, as confirmed by the user. Archived [V130](archive/Business_Central_Updates_V130.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V130 handoff — 2026-11-28

- **Current catalog V130.** [Workbook](archive/Business_Central_Updates_V130.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Aligned six BC 14.0 records with the Microsoft Application enhancements page and recorded the confirmed Administration classification for configuration templates. Archived [V129](archive/Business_Central_Updates_V129.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V129 handoff — 2026-11-28

- **Current catalog V129.** [Workbook](archive/Business_Central_Updates_V129.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Aligned four BC 14.0 records with the Microsoft Application enhancements page and linked the exact sections. Archived [V128](archive/Business_Central_Updates_V128.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V128 handoff — 2026-11-28

- **Current catalog V128.** [Workbook](archive/Business_Central_Updates_V128.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Aligned nine BC 14.0 records with the Microsoft Application enhancements page and linked the exact sections. Archived [V127](archive/Business_Central_Updates_V127.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V127 handoff — 2026-11-28

- **Current catalog V127.** [Workbook](archive/Business_Central_Updates_V127.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Set the registry creation-time feature to Application enhancements and User Interface and linked the specific Microsoft feature section. Archived [V126](archive/Business_Central_Updates_V126.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V126 handoff — 2026-11-28

- **Current catalog V126.** [Workbook](archive/Business_Central_Updates_V126.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Set the Functional Area to Inventory for the item creation prompts on sales and purchase documents, as confirmed by the user. Archived [V125](archive/Business_Central_Updates_V125.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V125 handoff — 2026-11-28

- **Current catalog V125.** [Workbook](archive/Business_Central_Updates_V125.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Classified four records for which the linked sources do not specify a more precise area. The Spanish VAT entry uses Country/region and Finance, with Spain in Country/Region. Archived [V124](archive/Business_Central_Updates_V124.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V124 handoff — 2026-11-28

- **Current catalog V124.** [Workbook](archive/Business_Central_Updates_V124.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Filled seven Product Area values with the Performance improvements and Server improvements headings from the linked Microsoft April 2019 release plan. Archived [V123](archive/Business_Central_Updates_V123.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V123 handoff — 2026-11-28

- **Current catalog V123.** [Workbook](archive/Business_Central_Updates_V123.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Updated one Product Area and ten Functional Area values using the linked Microsoft releases. Archived [V122](archive/Business_Central_Updates_V122.xlsx) byte-for-byte.
- **Pending audit.** Continue comparing records whose linked sources lack an exact feature title or a clear area label. Preserve documented Microsoft product categories and apply catalog conventions to functional process labels where the sources describe the relevant scope.

## V122 handoff — 2026-11-28

- **Current catalog V122.** [Workbook](archive/Business_Central_Updates_V122.xlsx) and [JSON](Business_Central_Updates.json) match for all 1,080 records. Preserved the Microsoft release category Finance for cross-environment master data management and cleared its functional area based on the linked synchronization guidance. Archived [V121](archive/Business_Central_Updates_V121.xlsx) byte-for-byte.
- **Pending audit.** Verify functional area candidates using existing sources. Some historical links only establish context or localization and need a specific source passage before reclassification.

## V121 handoff — 2026-11-28

- **Current catalog V121.** [Workbook](archive/Business_Central_Updates_V121.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Corrected the initial Jobs warehouse picking release to 20.0 and linked the original release plan. Verified the product and functional areas of the picking, terminology, and project receiving entries. Archived [V120](archive/Business_Central_Updates_V120.xlsx) byte-for-byte.
- **Pending research.** Continue the functional area audit and verify the separate 20.3 To-Job Bin Code enhancement for cataloging.

## V120 handoff — 2026-11-28

- **Current catalog V120.** [Workbook](archive/Business_Central_Updates_V120.xlsx) and [JSON](Business_Central_Updates.json) match across all 1,080 records. Corrected 13 Functional Area values using the existing Microsoft references. Archived [V119](archive/Business_Central_Updates_V119.xlsx) byte-for-byte.
- **Pending audit.** Continue source-level classification checks, including records whose exact catalog titles do not appear in their linked pages.

## V119 handoff — 2026-11-28

- **Current catalog V119.** [Workbook](archive/Business_Central_Updates_V119.xlsx) and [JSON](Business_Central_Updates.json) match across 1,080 records and all 17 fields. Added BC 13.13 on-premises compatibility with Chrome SameSite defaults for Microsoft Entra authentication. Archived [V118](archive/Business_Central_Updates_V118.xlsx) byte-for-byte.
- **Pending research.** Continue the remaining CU 13 evidence and queued historical release notes. Microsoft guidance lists the minimum update for each affected release branch. Keep the precise servicing version for AL external business event obsoletion pending.

## V118 handoff — 2026-11-27

- **Current catalog V118.** [Workbook](archive/Business_Central_Updates_V118.xlsx) and [JSON](Business_Central_Updates.json) match across 1,079 records and all 17 fields. Added the BC 26.0 CallStack method and UserControlHost page type. Added OnPreRendering details and its official documentation link to the existing PDF report post-processing entry. Expanded the existing SecretText entry with its two supported uses and dedicated Microsoft release-plan page. Archived [V117](archive/Business_Central_Updates_V117.xlsx) byte-for-byte.
- **Queue review.** Screened 5,099 additional distinct URLs from 5,480 requests, excluding both earlier batches, including 2,482 substantive public excerpts of restricted articles. Completed six feature or documentation reviews, three using saved official content, and tracked 107 failed access attempts. Remaining feature comparisons stay queued. Local extracts are in `.work/read-next5000-2026-11-27.jsonl`.
- **Pending research.** Continue feature comparisons. Verify the specific servicing version for AL external business event obsoletion. Microsoft Learn confirms applicability to BC 26 and later, while the blog reports AL 15.2. PR #27 contains V116. V117 and V118 are stacked above that commit.

## V117 handoff — 2026-11-27

- **Current catalog V117.** [Workbook](archive/Business_Central_Updates_V117.xlsx) and [JSON](Business_Central_Updates.json) match across all 17 fields and 1,077 records. Added six features verified against Microsoft evidence. Archived [V116](archive/Business_Central_Updates_V116.xlsx) byte-for-byte.
- **Queue review.** Screened 5,004 additional distinct page contents from 5,312 queued requests, excluding the previous batch. Completed 10 canonical content reviews and recorded 7 unsuccessful access attempts from the batch. Remaining partial content comparisons are still queued. The local extraction log is `.work/read-5000-2026-11-27.jsonl`.
- **Pending research.** Continue feature comparisons and confirm the BC24 AL folding candidate against versioned Microsoft evidence. PR #27 contains V116; V117 is based on that commit.

## V116 handoff — 2026-11-27

- **Current catalog V116.** [Workbook](archive/Business_Central_Updates_V116.xlsx) and [JSON](Business_Central_Updates.json) match across 1,071 records. Added AL Sticky Scroll and Go to Definition for Rec (21.1), and telemetry dimensions for RT0019 and RT0018 (21.4). Archived [V115](archive/Business_Central_Updates_V115.xlsx) byte-for-byte.
- **URL review.** Screened the extracted page content of 1,044 distinct URLs from 1,216 requests. Completed feature comparisons for three dedicated articles, and kept partial reviews queued. Two access requests returned 404. The local content extracts are in `.work/read-1000-2026-11-27.jsonl`. The BC 25 CUSTOMERCONTRACT dimension and BC 24 NumberSequence performance changes still need version and source verification.

## V115 handoff — 2026-11-27

- **Current catalog V115.** [Workbook](archive/Business_Central_Updates_V115.xlsx) and [JSON](Business_Central_Updates.json) match across 1,067 records. Consolidated four equivalent product-area labels across 39 records. The site displays English area names in both interface languages. The functional area audit found 21 distinct English labels. [V114](archive/Business_Central_Updates_V114.xlsx) was archived byte-for-byte.
- **Pending research.** Continue the queued application and platform evidence.

## V114 handoff — 2026-11-27

- **Current catalog V114.** [Workbook](archive/Business_Central_Updates_V114.xlsx) and [JSON](Business_Central_Updates.json) match across 1,067 records. The 13.10 reference to Making Tax Digital fraud prevention headers is historical context for the existing 14.25 configuration entry. The separate 14.27 automation entry retains its release evidence. [V113](archive/Business_Central_Updates_V113.xlsx) was archived byte-for-byte.
- **Pending research.** Continue the queued application and platform evidence.

## V113 handoff — 2026-11-27

- **Current catalog V113.** [Workbook](archive/Business_Central_Updates_V113.xlsx) and [JSON](Business_Central_Updates.json) match across 1,067 records and all 17 fields. Added user cache persistence reliability (21.2) and Copilot performance (22.5), also listed in 22.6. Archived [V112](archive/Business_Central_Updates_V112.xlsx) byte-for-byte.
- **Pending research.** Continue the queued application and platform evidence; the BC 13.10 header mention was resolved as historical context in V114.

## V112 handoff — 2026-11-26

- **Current catalog V112.** [Workbook](archive/Business_Central_Updates_V112.xlsx) and [JSON](Business_Central_Updates.json) match across 1,065 records. Added VAT report reminder DateFormula support (13.7). Archived [V111](archive/Business_Central_Updates_V111.xlsx) byte-for-byte.
- **Continue research.** Screened four queued Business Central 13 updates. The Norwegian SEPA KID change was already cataloged in 13.10. Compare the UK 13.10 fraud header item with later configuration and automation changes and continue remaining application and platform evidence.

## V111 handoff — 2026-11-26

- **Current catalog V111.** [Workbook](archive/Business_Central_Updates_V111.xlsx) and [JSON](Business_Central_Updates.json) match across 1,064 records. Added recovery from SQL Server crashes during installation (22.1), improved memory allocation during server startup (22.4), and improved thread allocation for web service endpoints (22.4). The two 22.4 changes are also listed for 22.5. Archived [V110](archive/Business_Central_Updates_V110.xlsx) byte-for-byte.
- **Continue research.** Review the remaining application and platform update notes. The Assisted Setup registration API and GetPaddedString still need versioned evidence.

## V110 handoff — 2026-11-26

- **Current catalog V110.** [Workbook](archive/Business_Central_Updates_V110.xlsx) and [JSON](Business_Central_Updates.json) match across all 17 fields and 1,061 records. Added debugger global-variable inspection performance (20.7), online SQL authentication performance (21.2), and dimension-code entry through web services (22.4). Corrected three existing German and UK entries to the earlier documented on-premises updates 14.22, 14.25, and 14.27. Archived [V109](archive/Business_Central_Updates_V109.xlsx) byte-for-byte.
- **Continue research.** The current System Application overview did not date the Assisted Setup registration API. The historic GitHub module path returned 404 and is eligible for its one retry. Continue feature-level review of pending update pages, including technical improvements, and seek historical version evidence for GetPaddedString.

## V109 handoff — 2026-11-26

- **Current catalog V109.** Added the modular System Application foundation (15.0), including the initial Assisted Setup module. Verified all 17 fields across 1,058 [workbook](archive/Business_Central_Updates_V109.xlsx) and [JSON](Business_Central_Updates.json) records. Archived [V108](archive/Business_Central_Updates_V108.xlsx) byte-for-byte.
- **Source queue.** Reviewed four pending Assisted Setup component references and two historical Microsoft articles. Checked the Microsoft Learn release overview, Microsoft Dynamics blog, Yun Zhu, Demiliani, ArvyDev and Daxly indexes against registered canonical links. One new Yun Zhu article describes GetPaddedString, also documented in 2023 by That NAV Guy. Keep the introduction of that method and the exact Assisted Setup registration API pending.

## V108 handoff — 2026-11-26

- **Current catalog V108.** [Workbook](archive/Business_Central_Updates_V108.xlsx) and [JSON](Business_Central_Updates.json) match across 1,057 records and all 17 fields. Added the Spanish SII operation date option (14.36) and corrected the mixed goods/services SII entry from 17.5 to the older documented on-premises 14.23 branch. [Archived V107](archive/Business_Central_Updates_V107.xlsx) retains its original bytes.
- **Pending research.** Continue the source queue and verify the assisted setup registration API against versioned evidence. The current System Application reference was retrieved.

## V107 handoff — 2026-11-25

- **Current catalog V107.** [Workbook](archive/Business_Central_Updates_V107.xlsx) and [JSON](Business_Central_Updates.json) match across 1,056 records and 17 fields. Consolidated the three equivalent Power Platform product-area labels into `Adapt faster with Power Platform`. The filter now has one Power Platform option covering 25 records. This changed the product-area field on 24 records. The [V106 workbook](archive/Business_Central_Updates_V106.xlsx) retains its original SHA-256 checksum.

## V106 handoff — 2026-11-25

- **Current catalog V106.** [Workbook](Business_Central_Updates_V106.xlsx) and [JSON](Business_Central_Updates.json) match across 1,056 records and all 17 fields. Added two distinct ABC Analysis reports in 2026 release wave 1, one built into Business Central and one in the Inventory Power BI app. Compared both titles, descriptions, release scope and sources against the full catalog. The [V105 workbook](archive/Business_Central_Updates_V105.xlsx) retains its original SHA-256 checksum.
- **Pending research.** Find build-level Microsoft evidence for the first minor release of the built-in report and versioned Inventory Power BI app evidence for the Power BI report. The electronic invoicing FAQ and assisted setup design guide were reviewed for introduction evidence and marked processed. Next, review the assisted setup module and registration API against the version 15 System Application transition and continue the pending Microsoft update queues.

## V105 handoff — 2026-11-25

- **Current catalog V105.** [Workbook](Business_Central_Updates_V105.xlsx) and [JSON](Business_Central_Updates.json) match across 1,054 records. V105 adds zero-rate VAT details in CFDI (14.10), retention on copied corrective sales documents (14.28), and French Tax Audit job queue performance (14.48). Each has corroboration in another Microsoft update branch. The [V104 workbook](archive/Business_Central_Updates_V104.xlsx) was archived with its bytes intact.

## V104 handoff — 2026-11-25

- **Current catalog V104.** The [workbook](archive/Business_Central_Updates_V104.xlsx) and [JSON](Business_Central_Updates.json) match across all 17 fields and 1,051 records. V104 adds North American CFDI credit memo relations and Dutch NT14 electronic tax declarations (14.10), plus Italian distribution of non-taxable withholding amounts (14.14), Dutch NT15 electronic tax declarations (14.21), XBRL label and presentation linkbase import (14.23), Italian reuse of external document numbers across fiscal years (14.26), Belgian Intervat version 9 (14.46), the Belgian EB Payment Journal vendor column (14.42), CFDI stamp cancellation status (14.45), the Swiss DTA report in the payment journal (14.49), EHF Billing 3.0 for finance charge memos and reminders (15.3), Norwegian SAF-T performance (14.17), and visible Activity Code fields in Italy (15.7). The original [V103 workbook](archive/Business_Central_Updates_V103.xlsx) was archived. Verified 18 additions and zero modified records against V103. The V104 snapshot is ready as a session commit.
- **Research continuation.** Screened regulatory sections in Spring 2019 CU 09–19. Check remaining items, including the UK Making Tax Digital headers, Italian non-taxable income type and Spanish SII validations, against earlier versions and official feature-level evidence. Also screened regulatory sections for CU 20–52, the last update in the Spring 2019 index. Prioritize cross-branch verification for the UK Making Tax Digital changes, Intrastat 2022, and CFDI, and continue with remaining historical feature evidence before moving to BC 15.

- **Cross-branch source checks.** Opened 58 of 89 update pages after retries from the BC 15, 16, 20, 21, and 22 release indexes. BC 20.7 and 21.1 corroborate the Belgian vendor column and BC 22.2 corroborates the Swiss DTA report. The CFDI stamp cancellation entry uses the confirmed 14.45 on-premises evidence. Verify equivalent coverage in later branches where blocked links prevented comparison. BC 15.10 corroborates the Norwegian SAF-T performance improvement first recorded here at 14.17. Continue with unreviewed BC 15 candidates, including the UK tax digital access-token change and North American annual cumulative vendor amounts, and preserve the access failures in the register.

- **Pending source queues.** Use the [source archive workflow](source_archive/README.md) to list links awaiting a first attempt and pages awaiting feature review. Record discoveries before opening them. An access failure stays in the queue for one retry. A second failure archives the URL as dead. Start each session with the pending queues and resume discovery from approved source indexes after the queues are cleared.

- **Queue review.** Reviewed five pending Yun Zhu articles. Archived four after catalog comparison; the notification bar article was subsequently matched to the existing Business Central 30.0 entry after verifying two Microsoft Learn pages. Two pending Microsoft retries resolved to canonical update pages. BC 20.10 corroborates the existing CFDI cancellation feature. The canonical update pages remain queued for the rest of their content.

- **Latest feature review.** Added free text on individual Norwegian VAT return lines from Spring 2019 CU 35 (14.36, 433241), corroborated by BC 20.1 (433243). Archived the BC 30.0 notification comparison in the register. Reviewed four more pending Microsoft Learn guides covering Company Hub, late payment prediction, and reusable report themes and layouts. Those capabilities have existing entries.

- **Platform feature review.** Include application, platform, development, administration, reporting, and localization changes in the pending-source review. Use the linked Microsoft evidence as the primary source when available. V104 adds improved Sync-NavApp and Sync-NavTenant upgrades, better directory-failure telemetry, and Sync-NavApp CommitPerTable support. Continue with the remaining platform and application sections alongside the regulatory sections.

- **Pending queue handoff.** Opened six previously unattempted Microsoft Learn guides. Archived the AL boolean operators, fixed asset maintenance, and v26 upgrade guides after review. The electronic invoicing FAQ, assisted setup guide, and ABC Analysis Power BI report need feature and introduction-version comparisons.

## V103 handoff — 2026-11-25

- **Current catalog.** [V103 workbook](archive/Business_Central_Updates_V103.xlsx) and [generated JSON](Business_Central_Updates.json) contain 1,033 records. Added audit name FlowFields in 29.0 and six historical regulatory changes: Belgian Intrastat format for 2019 (13.2, 290306), Dutch Digipoort VAT taxonomy for 2019 (13.3, 294259), separate DACH VIES print/XML reports (13.3, 293896), Russian VAT Ledger support for 20% VAT (13.6, 304128), Mexico CFDI substitution references in the North American application (14.5, 320138), and KID printing on Norwegian sales documents (14.8, 332937). Revised eight existing features: record creator and modifier avatars, AL interface default implementations, the Recent Record virtual table, Payables Agent purchase order matching, the table extension data model, inherited tooltips, Record.IsDirty, and financial report packages. Microsoft release notes corroborate the avatar and AL interface release entries. The Recent Record entry still needs official documentation.
- **Verification.** Compared all 17 fields across all 1,033 workbook and JSON records, checked revised titles and descriptions against the entire catalog for duplicates, and confirmed workbook styles and table ranges. The archived [V102 workbook](archive/Business_Central_Updates_V102.xlsx) is byte-for-byte identical to its baseline.
- **Source discovery.** The discovery pass opened 316 URLs from approved source indexes and their linked pages. The [source scan register](source_archive/scanned_urls.json) captures newly discovered links, their parent pages, and open review work. Prioritize pending Microsoft Support release indexes and KBs, then continue the approved blog archive pagination and verify feature-level evidence. LinkedIn returned HTTP 999, Hougaard and Think About IT returned HTTP 403, and one linked page returned HTTP 404 during discovery.

- **Article content review.** The ArvyDev and Daxly wave 2 roundups were sampled for Payables Agent and table extension changes and cross-checked against the Microsoft 29.0 release notes. Both changes matched existing entries. No new feature was verified in this batch. The roundup review remains open for the remaining topics. A dedicated Yun Zhu batch identified one new catalog entry for the four audit-name FlowFields, verified with the [system-field guide](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-table-system-fields) and AL runtime mapping. Three dedicated articles supplemented existing entries for tooltips, Record.IsDirty, and financial report packages. The Yun Zhu articles on Company Details and worksheet layout did not establish an introduction release. The Fabric mirroring article describes a 29.1 environment, but the available release notes do not establish the minimum version for the preview. Keep that version pending and continue with the remaining dedicated articles.

- **Secondary-source coverage audit.** Opened 20,517 of 21,361 distinct requested URLs across 37 host routes, including 2,908 pagination URLs. The numbered Business Central indexes reached 182/182 pages for Yun Zhu and 300/300 for MSDynamicsWorld. Reached 4 pages in Kauffmann's Business Central category and 38 pages in Waldo's Dynamics NAV category. Added 15,250 URLs to the [scan register](source_archive/scanned_urls.json), including linked Microsoft references. Reached 1,801 of 1,801 article links from the Yun Zhu index and 3,000 of 3,000 stories from the MSDynamicsWorld index. The audit lists 12 known secondary URLs yet to open in this pass. Feature-level evidence review remains open. Catalog entries require evidence of a feature added, removed, or improved in Business Central. Hougaard and Think About IT returned HTTP 403, including for their public sitemaps. LinkedIn returned HTTP 999, and the Dynamics User Group forum returned repeated HTTP 429 responses. Reddit returned a shell without public posts and HTTP 403 on its public listing endpoints. The Viva Engage shell returned HTTP 200 without exposing posts. The local audit logs under `.work/` retain attempted URLs and discovered links for resuming coverage.

- **Historical update review.** Reviewed the regulatory sections of Spring 2019 CU 01–05. CU 01 repeats the Russian 20% VAT Ledger change from BC 13.6. CU 04 identifies the CFDI change as application version 14.5. SAF-T, FatturaPA attachments, and the Italian self-billing XML change already have catalog entries. The Spanish SII update and UK Making Tax Digital test API changes need more specific evidence. Screened CU 06–08 and added Norwegian KID printing. DIOT, UTF-8 audit exports, and the Italian VAT posting group filter already have entries. Check the Mexican CFDI postal code and time zone change and Italian withholding options before continuing from CU 09 (February 2020).

## Prior catalog handoff — 2026-11-23

- **V102 catalog.** [Business_Central_Updates_V102.xlsx](archive/Business_Central_Updates_V102.xlsx) and its [generated JSON](Business_Central_Updates.json) contain 1,026 records. V102 keeps the 28.1 introduction of report layout status and the 29.0 extension-layout enhancement as separate entries. The 28.1 entry links to the archived release plan and the dedicated Yun Zhu article. Both entries link to the functional guide.
- **V102 verification.** Compared eight edited records against the full catalog using titles, descriptions, release milestones, countries, and sources. No duplicate normalized titles or descriptions by country or region were found. All 17 fields matched across all 1,026 workbook and JSON records. The original V101 workbook was archived with its checksum preserved.
- **Release evidence to revisit.** The 28.0, 28.1, and 28.2 notes all list the two auditor API features. V102 uses 28.2 for the June 14 general availability because the specific plans date both features to June and the 28.2 notes corroborate their availability. Seek build-level evidence for the earliest rollout. The withholding-tax feature is listed as generally available in the 28.2 notes while the archived plan gives October 2026. Its rollout needs reconciliation.
- **Functional area audit.** V100 had 572 blanks (55.8%). During the transition to V100, the 932 records matched by title, minor release, and country or region retained their field state (478 blank and 454 populated). The 94 unmatched records in V100 all had a blank area. V101 assigned 53 previously blank areas and cleared 3 confirmed misclassifications. It now has 504 populated areas and 522 blanks. The matrix reads the field directly.
- **Verification.** All 17 catalog fields matched across all 1,026 V101 workbook and JSON records. Only the 56 intended Functional Area values changed. Styles and tables were preserved. The normalized duplicate check by title or description and country or region found no duplicates. The archived V100 workbook retains its original checksum.
- **Next starting point.** Work through the remaining blank areas with specific official guides and compare them against the [Microsoft business functionality taxonomy](https://learn.microsoft.com/en-us/dynamics365/business-central/across-business-functionality). Inspect populated entries for further misclassifications. Revisit cross-functional cases such as recurring lines and invoice posting policies across sales and purchasing when the single-area convention is settled. Keep infrastructure, administration and client capabilities without a documented business process unassigned. Continue the prior historical source work below.

## Prior research handoff — 2026-11-21

- **Current catalog.** [Business_Central_Updates_V100.xlsx](archive/Business_Central_Updates_V100.xlsx) and its [generated JSON](Business_Central_Updates.json) contain 1,026 records. [Pull request #10](https://github.com/VanniMartignago/BCHistory.github.io/pull/10) was merged into `main`.
- **Verification.** The V100 session verified workbook-to-JSON parity, checked normalized titles and descriptions for duplicates by country or region, and consolidated three confirmed duplicates. The [V100 changelog](log_pr/2026-11-21-update-bc-features-v100.md) records the comparison and feature changes.
- **Next starting point.** Resume the historical Microsoft Support review by finding approved alternative routes for unavailable KB articles. Compare historical features and candidates for specific minor releases against V100. Continue article-level review of approved complementary archives, verify the cited official references, and compare eligible features with V100. Full archive coverage remains open.
- **Open evidence gap.** Microsoft references disagree on the minor release that introduced the Mexico DIOT file format. Keep the introduction release pending until the evidence is reconciled.
- **BC 13 research in progress.** Screened the official cumulative update index and the regulatory sections of CU 02, 03, 06, 07, 08, 10, and 13. Compare the pending candidates in the [source scan register](source_archive/scanned_urls.json), continuing with UK fraud prevention headers (318233). Continue extracting the remaining individual KB links from the October 2018 on-premises index. Review the feature evidence from the Waldo and Kauffmann archive pages reached in the coverage audit.
- **Coverage review.** The V100 catalog has entries for BC 13 through 30. The configured BC 15.0–29.1 Learn URL matrix has 72 processed routes and 14 failed routes, with route status distinct from feature-level coverage. Use archived wave plans for unavailable major-release routes and Microsoft Support for 15.1, 15.5 and 18.1. The Support KBs for 17.7 and 18.1 both document the Spanish SII negative-line export option. Compare branch dates and earlier KBs before assigning the introduction version. Keep the Italian 15.5 withholding tax value and the 18.1 Belgian SEPA and Mexican CFDI changes in the verification queue. Continue from the version 14, 15 and 18 Support indexes and the unreviewed complementary archive pages.
- **Full source review in progress.** Recursive discovery attempted 8,462 distinct URLs and saved 6,523 readable extracts under `.work/full-coverage-extracts/`. Microsoft Learn returned HTTP 429 for 1,660 attempts. Resume after the rate limit clears with the per-host pause enabled, then compare the extracts at feature level before marking scope complete. Kauffmann category pages 2 and 3 were reached using web retrieval; page 4 was inaccessible. BC 15.1 KB 4528699 confirms DIOT on that branch. No DIOT item was found in BC 14.5 or 14.6 KBs. Keep the separate BC 26.2/26.3 DIOT file-format discrepancy open. The 92 previously verified candidate records reconcile with V100, including the statistical-accounts title alias. Catalog version remains V100. Session closure verified workbook-to-JSON parity for all 1,026 records and found no duplicate normalized titles or descriptions by country or region. Raw extracts and request logs are local inspection files.
