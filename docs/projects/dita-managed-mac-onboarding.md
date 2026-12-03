# DITA Sample: Managed Mac Onboarding Guide

**Type:** Structured authoring (DITA XML) · **Audience:** New hires receiving a company-managed Mac · **Tools:** DITA, DITA Open Toolkit, XML, CSS

**Origin:** My first DITA project, written for this portfolio by converting my [Markdown onboarding guide](managed-mac-onboarding-guide.md).

[Read the published HTML output](../assets/pdfs/dita/managed-mac-onboarding/out/index.html){ .md-button .md-button--primary } [About the DITA set](dita-managed-mac-onboarding-guide.md){ .md-button } [View the DITA source](https://github.com/MackMike/michael-scarborough-technical-writing-portfolio/tree/main/docs/assets/pdfs/dita/managed-mac-onboarding){ .md-button }

## Context

Many documentation teams write in DITA, where content is split into small, typed topics that can be reused and assembled into different outputs. I wanted to show I can work that way. Converting a guide I had already written let me focus on structure instead of content, and it gives readers the same material in two formats to compare.

## Constraints

The hardest part was learning to think in topics. The Markdown guide reads top to bottom. DITA asks you to break content into minimal, self-contained pieces by type, so that they can be reused. Looking at familiar content through an entirely new structure was daunting. I'm still learning how maps are used, so I limited the scope to core topic types, one map, and HTML5 output, and left reuse and conditional processing for later.

## Decisions

I split the guide by information type: an overview concept, a prerequisites reference, tasks for initial setup, Zscaler, and apps, a readiness check, a support-information reference, and a troubleshooting topic, all assembled by one map. I built the output with the DITA Open Toolkit, which caught content-model errors I then fixed, such as the required element order in task topics. A custom stylesheet and a build script make the output readable and repeatable.

## Result

The published HTML output can be read without opening any XML. The source files and map are on GitHub, and the Markdown version of the same guide is one click away for comparison.
