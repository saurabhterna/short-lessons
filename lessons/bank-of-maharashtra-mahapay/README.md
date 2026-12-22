# Who approved ₹92.54 crore in transfers?
Bank of Maharashtra · MahaPay · Part 1 · [Watch on YouTube · 2:48](https://www.youtube.com/watch?v=SewCU7EL4GA) · [Lesson and chapters](https://saurabhterna.github.io/short-lessons/lessons/bank-of-maharashtra-mahapay/) · [Captions](captions.vtt)

> I submit a ₹10 lakh bill for a road contractor. My manager, Priya, logs in with a one-time password (OTP) and checks the invoice. She calls me. “The bill is correct, but I can’t clear it.” Why?

1. **Follow the payment request** — In this example, I’m the maker. I enter ₹10 lakh and the contractor’s account number. When I click Submit, the payment waits for a second person to check it. The contractor hasn’t been paid yet.
2. **Check what Priya can approve** — Priya is the checker. Her OTP lets her log in. Her approval limit is ₹5 lakh, so the ₹10 lakh bill goes to the finance head. He confirms the amount and recipient, and the bank checks the daily limit before releasing the money. These roles and amounts illustrate one possible setup.
3. **Check the evidence behind “approved”** — Pune Police suspected access to the MahaPay server. The bank’s 19 December disclosure confirmed a cyber incident and left the cause open. To test an approval, compare the original instructions, the approver’s authority and the account that received the money. If an approval covered a batch, check which transfers were in that file. The transfer count alone can’t tell us how many OTPs were used.

### Quick check
Priya’s login OTP is valid. Her limit is ₹5 lakh. Can she release the ₹10 lakh payment herself?

<details><summary>Show answer</summary>

No, it needs someone authorised for ₹10 lakh. A second login code doesn’t raise Priya’s limit. The payment should stay pending until the required approver confirms the amount and recipient and the other checks pass.

</details>

### Read more
[Bank of Maharashtra’s 19 December 2026 disclosure](https://bankofmaharashtra.bank.in/writereaddata/documentlibrary/f3d0dcea-3afc-47e8-ba0f-4c74c6c3cb78.pdf) · [Bank of Maharashtra’s corporate user limits, page 2](https://bankofmaharashtra.bank.in/writereaddata/documentlibrary/8fb7000a-35b7-4dbb-9cff-bd84cc1b0615.pdf#page=2) · [Hindustan Times on the MahaPay investigation](https://www.hindustantimes.com/india-news/925-crore-siphoned-from-key-bank-of-maharashtra-accounts-in-cyberattack-routed-through-1-100-accounts-bcci-mrrda-mukhyamantri-gram-sadak-yojana-101797727605068.html) · [The Economic Times on the police transaction figures](https://economictimes.indiatimes.com/industry/banking/finance/banking/rs-92-crore-cyber-fraud-at-bank-of-maharashtra-bcci-and-maharashtra-government-accounts-targeted/articleshow/136888086.cms) · [OWASP on transaction authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)

[All lessons](../../README.md)
