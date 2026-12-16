# Who controls your AI agent?
OCI IAM & MCP Gateway · [Watch on YouTube · 2:11](https://www.youtube.com/watch?v=KTp_5mPNLZ0) · [Lesson and chapters](https://saurabhterna.github.io/short-lessons/lessons/agent-control/) · [Captions](captions.vtt)

> I unlocked my phone to show you one photo. Why are you swiping?

1. **Define the task** — I ask my agent to find a photo from Singapore. Through the Model Context Protocol (MCP), it can call tools. It only needs search and view.
2. **Check the token** — OCI Identity and Access Management (IAM) issues a scoped OAuth access token. The MCP server checks its validity, audience and scopes before allowing the requested action.
3. **Limit the tools** — In Oracle Integration’s MCP Gateway, use tool filters to allow search and view. The agent can find the photo. The gateway blocks delete calls.

### Quick check
An agent retrieves invoices. Who should be able to approve the payment?

<details><summary>Show answer</summary>

Only an authorized approver. A prompt guides behavior. Leaving the approval tool out of the agent’s permissions enforces the boundary.

</details>

### Read more
[OCI IAM for MCP servers](https://blogs.oracle.com/cloud-infrastructure/securing-mcp-servers-with-oci-iam) · [Oracle Integration MCP Gateway](https://blogs.oracle.com/integration/introducing-oracle-integration-mcp-gateway-governed-access-for-enterprise-ai-agents)

[All lessons](../../README.md)
