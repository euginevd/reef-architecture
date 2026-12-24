---
id: STD-054
name: Secure settings
owner: Chief information security officer
type: standard
strength: must
---

1. **Hardened (must):** every server, laptop, network device, cloud account and bought service starts from approved secure settings. Those are the CIS Benchmark for it, or the supplier’s own security guide if there isn’t one, with any change the CISO approves. Default accounts, old sign-in methods and services nobody needs are off.
2. **Approved software only (must):** only software the group has approved can run on servers and laptops. Office macros from the internet are blocked.
3. **Kept that way (must):** settings are compared with the approved ones at least monthly, and a difference is fixed or explained.
4. **Email (must):** every domain the group owns tells other mail systems to refuse email that fakes its name, and incoming email is checked for bad links and files.

Why: most attacks use a default nobody changed, or an email that looks real.  
Passes: a new server matches its approved settings, and a fake email in the bank’s name is refused.  
Fails: a firewall still has its factory password, or someone can run a program they downloaded.
