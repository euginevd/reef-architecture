---
id: STD-010
name: Sharing inside the group
owner: Chief information security officer
type: standard
strength: must
---

1. **Approved interfaces only (must):** one company gets data from another only through an approved, recorded interface, with an owner and a yearly review ([PAT-001](../patterns/pat-001-interface.md)).
2. **Never shared (must):** health details, and anything about a suspicious matter report, never go to another company.
3. **Group functions see less (must):** security sees logs with customer data masked, and finance sees costs and totals.

Why: they’re separate legal companies, the Privacy Act protects health details, and tipping off a customer about a report is an offence.  
Passes: the account check returns yes or no through the hub, with no reason, and names are masked before logs reach the security team.  
Fails: UnderCover reads the bank’s database, the bank tells UnderCover that a report was made, or finance gets a list of customers.
