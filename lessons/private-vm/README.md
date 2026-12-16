# How do I reach a private VM?
OCI Bastion · [0:41 video and chapters](https://saurabhterna.github.io/short-lessons/lessons/private-vm/) · [MP4](lesson.mp4) · [Captions](captions.vtt)

> A technician needs 30 minutes in a locked server room. Would you give them a permanent key?

1. **Authorize the visit** — Use OCI Identity and Access Management (IAM) policies to control who can create a Bastion session for the intended target.
2. **Open a temporary path** — OCI Bastion provides a time-limited route to a private virtual machine. The network must allow the connection, and the VM still checks the SSH credentials.
3. **Check expiry** — Verify access during the maintenance window and confirm the expired session no longer works. Use OCI Audit to review who created the session and when.

### Quick check
The technician returns tomorrow. Can they reuse yesterday’s expired session?

<details><summary>Show answer</summary>

No, they need a new authorized session. The time limit applies to the session. A new session requires authorization, even for the same VM.

</details>

### Read more
[OCI Bastion overview](https://docs.oracle.com/en-us/iaas/Content/Bastion/Concepts/bastionoverview.htm) · [OCI Audit overview](https://docs.oracle.com/en-us/iaas/Content/Audit/Concepts/auditoverview.htm)

[All lessons](../../README.md)
