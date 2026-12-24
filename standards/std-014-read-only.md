---
id: STD-014
name: Privileged access
owner: Chief information security officer
type: standard
strength: must
---

1. **Read-only (must):** people have read-only access to the cloud outside Sandbox. Changes go through the pipeline.
2. **Least privilege (must):** managers approve access and review it every quarter. Admin roles last only as long as the job.
3. **Emergency access (must):** break-glass accounts are for when sign-in or the pipeline is down, and every use raises an alarm.
4. **Admin machines (must):** admin work is done from a separate, locked-down machine, and never from the one used for email and the web.

Why: a stolen login can’t change anything, old access doesn’t build up, and people can still fix an outage.  
Passes: an engineer changes a prod setting in Git, an admin role ends by itself, and security gets an alert when a break-glass account is used.  
Fails: an engineer changes prod in the console, ten people hold a standing admin role, or an admin manages Entra ID from the laptop they read email on.
