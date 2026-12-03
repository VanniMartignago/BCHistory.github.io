# Use new IncStr parameter to change integers by more than 1 in string variables

## Properties

- **BC major version** 26
- **BC minor release** 26.0
- **Release wave** 2025 release wave 1
- **Change** Enhancement
- **Product area** Development
- **Cloud** Yes
- **On-premises** Yes

## Description

The IncStr method on Text types lets you increase a positive number or decrease a negative number inside a string variable by 1. This method is useful when you handle iterations that involve number series. If you wanted to change the number by more than 1, you had to write extensive custom logic. To simplify these scenarios, the IncStr method now supports an optional increments parameter to change the number by more than 1. The new overload of the IncStr method supports increasing or decreasing a number in a string variable by any amount. With this method, you can increment number series or similar series by more than one position in a single step. To decrease a positive number, use a try function to handle...

## Sources

- [Primary source](<https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-26-0>)
