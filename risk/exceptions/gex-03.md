# GEX-03

- **Number:** GEX-03
- **Owner:** Head of cloud
- **Status:** Draft
- **Signed by:** Nobody yet
- **Good until:** 23 December 2027, if it’s signed
- **Project:** landing-zones, on Azure
- **Company:** Every company with Restricted data on Azure

*A draft allows nothing. It’s on the [risk and exception form](../../templates/exception-request.md).*

## Standard

[STD-003.2](../../standards/std-003-encrypted-everywhere.md): “Restricted data uses keys the group holds”.

## Why

On AWS and Google Cloud the keys stay in the group’s own Thales hardware. On Azure they’re made there, then imported into a Managed HSM, so a copy lives inside Azure.

## Risk

Microsoft, or someone who gets into Azure, could use a key without the group’s hardware saying yes. **Medium:** it needs a serious failure at Microsoft.

## In the meantime

- Each company has its own keys, and its own people look after them.
- Two people have to be there to import one.
- The group keeps the original, and can switch the Azure copy off.
- The landing zone’s part of Azure is code only. Sentinel does run in Azure, and its keys are in [GEX-20](../exceptions.md#gex-20).
- None of the points above has been proven live.

## End date

23 December 2027. LZ-33 looks at holding the keys outside Azure. If that can’t be done by then, Restricted data stays off Azure.

## Who agreed

Nobody yet. The chief information security officer approves it, and the business owner accepts what’s left.

## What’s left

Medium: the group can switch a key off, and can’t prove nobody else used it.

## Comes back early if

Restricted data is about to go on Azure, or Microsoft offers keys held outside it.
