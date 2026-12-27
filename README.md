# Twiggy Genie
Food ordering over MCP: commerce API, MCP server (`/mcp`) and a web agent.

## Run
    pip install -r requirements.txt
    export LLM_API_KEY=... LLM_BASE_URL=https://api.groq.com/openai/v1 LLM_MODEL=<a tool-calling model>
    uvicorn app:app --port 8000
Set DATABASE_URL to a Postgres URL in production.

## Test token
    curl -X POST URL/api/eval/token -H 'Content-Type: application/json' -d '{"diet":"veg","allergens":["peanut"],"city":"Bengaluru","budget":500}'
Connect MCP Inspector to URL/mcp with header `Authorization: Bearer <token>`.

## Evals
    python evals.py URL 25
Refusal cases count any reply as success, so this check is rough. Errored runs count as failures.

Results: not run yet.
