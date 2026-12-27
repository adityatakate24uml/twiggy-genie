# Architecture
Browser -> FastAPI -> agent (LLM) -> MCP client -> /mcp -> tools -> database.
- Guardrails are code: diet and allergen checks on search, cart, preview and order.
- Confirmation ids are stored per user with a cart snapshot and 5 minute expiry, and are single use.
- Genie places an order only if this message is "yes"/"confirm" and the preview came from an earlier turn.
- Restaurant descriptions never reach the model.
- Order status is computed from elapsed time (one step per minute).

## Limits
Chat history is in memory. Closed means `is_open: false`. No streaming. No unit tests or profile editing.
Allergies typed only in chat are left to the model; code enforces the saved profile.
Orders above Rs 2000 need one explicit "confirm", not two separate replies.
