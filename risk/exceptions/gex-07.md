# GEX-07

- **Number:** GEX-07
- **Owner:** Chief information officer
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 23 December 2027, if it’s signed
- **Project:** Cloudflare, Microsoft 365, ServiceNow and GitHub
- **Company:** Every company

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-001](../../standards/std-001-residency.md): Confidential and Restricted data is “stored and processed in Sydney and Melbourne only”.

## Why

They’re bought as a service. Microsoft stores the main data in Australia, and doesn’t promise to process it all here. ServiceNow’s answer has to come from its contract. GitHub offers storage in Australia on one version, and nobody has recorded that the group is on it. Cloudflare can [open traffic in Australia only](https://developers.cloudflare.com/data-localization/region-support/), and nobody has recorded that it’s set to.

## Risk

Customers’ details, staff email or code are handled in another country. **Too high:** Cloudflare sits in front of every customer app, and the bank alone has about 2 million customers.

## In the meantime

- GitHub and ServiceNow are classed Confidential, so customer data isn’t allowed in either. Not checked.
- Microsoft’s standard terms already keep email, files and chats stored in Australia.
- [STD-006](../../standards/std-006-data-loss.md) will stop Restricted files leaving by email or Teams, once Purview’s rules are designed.

## End date

23 December 2027, with Cloudflare checked by 28 February. The owner gets a written answer from each supplier, turns on the settings that keep data here, and takes what can’t be met to the board.

## Who agreed

Nobody yet. The group risk committee approves it, because the owner is the CISO’s manager. Each company’s board agrees to the plan, because it’s Too high.

## What’s left

Too high until Cloudflare’s setting is shown. Medium after that: Microsoft may still process some of it elsewhere.

## Comes back early if

A supplier moves its data centres, or customer data turns up in ServiceNow or GitHub.
