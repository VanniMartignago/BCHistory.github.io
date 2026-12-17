# Feature research V237 — 2026-12-16

Baseline V236, result V237. Added 1; modified 0.

- **Make customized page fields editable** (BC 27.0). Microsoft states that from runtime 16.0 fields added through page customization can be editable when permitted by `AllowInCustomizations`; `AsReadWrite` and `AsReadOnly` control editability, while the default remains read-only. The Microsoft runtime table maps runtime 16.0 to BC 27.0. This is a later enhancement to BC 23 field customization, which initially added fields. Primary reference: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-allowincustomizations-property. Runtime mapping: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-choosing-runtime. Preview and GA dates remain unknown; cloud and on-premises are project defaults, not separate confirmed claims.

Excel/JSON parity checked for all 1,178 records. [Reviewed URLs](reviews-200-nightly-new.txt); the 200-review batch remains in progress.
