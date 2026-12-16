# Which OCI security service do I need?
OCI security services · [6:09 video and chapters](https://saurabhterna.github.io/short-lessons/lessons/security-map/) · [MP4](lesson.mp4) · [Captions](captions.vtt)

> At a bank, who checks my ID, who guards the vault and who reviews the alarms?

1. **Who gets access?** — A teller’s badge identifies them. IAM policies define what they can do. Network security groups restrict which systems can communicate.
2. **What protects the records?** — OCI Vault manages encryption keys. Data Safe can identify sensitive database fields and mask them in a test copy.
3. **Prevent or detect?** — Security Zones can reject changes that violate a policy. Cloud Guard detects risky configurations and can trigger configured responses. Audit records API activity for review.

### Quick check
A team must prevent a prohibited resource configuration at creation time. Which service fits?

<details><summary>Show answer</summary>

OCI Security Zones. An applicable Security Zone policy can reject the operation. Audit provides a record of activity for later review.

</details>

### Read more
[OCI security services](https://docs.oracle.com/en-us/iaas/Content/Security/Concepts/security_features.htm) · [Getting started with Security Zones](https://docs.oracle.com/en-us/iaas/Content/security-zone/using/get-started.htm)

[All lessons](../../README.md)
