# Troubleshooting Compliance Failures on Jamf-Managed Macs

**Type:** Internal KB article · **Audience:** Help Desk, desktop support, and Mac engineers · **Tools:** Markdown, MkDocs, Mermaid

**Origin:** Based on a common problem I supported as a macOS engineer at BlackRock: Macs that stopped reporting to Jamf Pro.

[Read the article](jamf-managed-mac-compliance-troubleshooting-article.md){ .md-button .md-button--primary } [View the Markdown source](https://github.com/MackMike/michael-scarborough-technical-writing-portfolio/blob/main/docs/projects/jamf-managed-mac-compliance-troubleshooting-article.md){ .md-button }

## Context

When a Mac stops reporting to Jamf Pro, the problem shows up in different places. Users open tickets because Self Service stops working or a certificate request fails. Engineers notice a Mac that hasn't checked in for weeks and is missing updates. Each symptom can have a different cause: stale inventory, a broken MDM channel, a failed policy, or a control that really is missing. Without a shared process, technicians often jump straight to re-enrollment, the slowest and most disruptive fix.

## Constraints

Readers are in the middle of a ticket, with a user waiting. Their skills range from Help Desk staff who know the Jamf Pro console to engineers who use the `jamf` binary. The article also had to work across Jamf environments, where some settings live in different places on different macOS versions.

## Decisions

I organized the article by symptom instead of by procedure. A table at the top sends readers straight to the check that matches what they see, and a decision-flow diagram answers the first question: is the Mac talking to Jamf at all? Fixes run from least to most disruptive, and re-enrollment has its own section with clear criteria for when to use it. A scope note says up front that Blueprints and Compliance Benchmarks report device state differently.

## Result

A technician can start from their symptom instead of step 1, rule out the common causes with four commands, and escalate with a checklist that answers the engineer's first questions in advance.
