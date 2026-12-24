---
id: STD-009
name: Companies and environments kept apart
owner: Chief information security officer
type: standard
strength: must
---

1. **Companies (must):** each company has its own accounts, network, encryption keys and people groups, and traffic between companies always passes the firewall.
2. **Environments (must):** prod and nonprod never talk to each other.
3. **Systems (should):** inside a company, a system reaches only the systems it needs.

Why: trouble in one company can’t spread, and a weaker test system can’t be a way into prod.  
Passes: UnderCover’s app runs in UnderCover’s accounts, and test uses its own copy of every service.  
Fails: two companies’ apps share one account, or a test app reads a prod database.
