# My ticket is confirmed. Why can’t I check in?
OCI workload resilience · [Watch on YouTube · 2:28](https://www.youtube.com/watch?v=r931c-Gs2aU) · [Lesson and chapters](https://saurabhterna.github.io/short-lessons/lessons/protecting-oci/) · [Captions](captions.vtt)

> My seat is 12A. Will I still have it when the main system comes back?

1. **Protect the route** — Place a web application firewall at the public entry point. Keep the app and database private. Use network security groups to allow only the required connections.
2. **Test the journey** — Monitor a test booking all the way to a boarding pass. If the database fails, switch to a prepared standby using the team’s recovery plan.
3. **Reconcile the data** — A bad update can reach the standby too. Practise restoring a clean backup in isolation. Measure recovery time and compare bookings, seat assignments and missing transactions.

### Quick check
The backup system serves requests, but my pass shows seat 14C. Is recovery complete?

<details><summary>Show answer</summary>

No, reconcile the seat and booking first. Availability is only one test. Verify business data against a trusted record before declaring recovery complete.

</details>

### Read more
[Oracle Data Guard role transitions](https://docs.oracle.com/en/database/oracle/oracle-database/21/dgbkr/using-data-guard-broker-to-manage-switchovers-failovers.html) · [OCI backup practices](https://docs.oracle.com/en/solutions/oci-best-practices/back-your-data1.html)

[All lessons](../../README.md)
