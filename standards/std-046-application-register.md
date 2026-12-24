---
id: STD-046
name: Application register and budget
owner: Architecture review board
type: standard
strength: must
---

1. **Register (must):** every app has a record in the group’s register, with its owner and a four-letter code that’s never reused, and everything it runs carries the platform’s required tags.
2. **Budget (should):** each account has a monthly budget, with alerts.

Why: someone answers for every system, and a mistake shows up in days, not on the bill.  
Passes: the code on the design matches its record and its tags, and an alert goes out at 80% of the budget.  
Fails: a database runs and nobody can say whose it is, or the first sign of trouble is the bill.
