# My key. Your room?
Oracle AI Security Mesh · [Watch on YouTube · 2:20](https://www.youtube.com/watch?v=C3dkHco61bw) · [Lesson and chapters](https://saurabhterna.github.io/short-lessons/lessons/security-mesh/) · [Captions](captions.vtt)

> My key opens room 305. What if it opens 306 too?

1. **Identify the guest** — Signing in proves who I am. The hotel app still needs to check whether I’m allowed to see this particular booking.
2. **Verify the finding** — The team gives Oracle AI Security Mesh access to the test app and approves a test plan. Agents check the access boundary and confirm unexpected results.
3. **Check both outcomes** — The team reviews and applies a fix to the booking service. Retest with two guests. I can see my booking, and yours stays private.

### Quick check
After a fix, neither guest can open a booking. Did the fix work?

<details><summary>Show answer</summary>

No, guests must still see their own bookings. Test an allowed request and a denied request. A blanket denial breaks the service for the right guest.

</details>

### Read more
[How Oracle AI Security Mesh works](https://blogs.oracle.com/ai-and-datascience/introducing-oracle-ai-security-mesh)

[All lessons](../../README.md)
