# Running objects in actions defaults to UI descriptors on target object

## Properties

- **BC major version** 26
- **BC minor release** 26.0
- **Release wave** 2025 release wave 1
- **Change** Enhancement
- **Product area** Development
- **Cloud** Yes
- **On-premises** Yes

## Description

When you add actions that run pages and reports in AL, you specify the AboutText and AboutTitle properties. To keep consistency and enable reuse, these actions now default to the AboutText and AboutTitle of the report or page object you target when the action appears in the Report Explorer. This change also makes sure that existing actions get the AboutText and AboutTitle from the targeted object. For pages, actions to reports default to the Tooltip on the target report. When you specify the RunObject property in an action and refer to a page or report, the action uses the AboutText and AboutTitle properties from the targeted page or report application object in the Report Explorer. If you specify these...

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-26-0>)
