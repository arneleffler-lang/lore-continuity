# LORE Continuity

Check the token budget before a model call and carry the next step into another chat. The examples below run offline without dependencies. The hosted MCP service is separate from this client code.

## Run locally

Use Python 3.10+ or Node.js 20+. Unzip the folder, open it in a terminal and run either pair.

```sh
python3 lore.py
python3 test.py
```

```sh
node examples/demo.mjs
node test.mjs
```

The example has 1,600 tokens left. A forecast of 3,000 more would put the total at 13,400. The local policy refuses the call. Use guarded_call in Python or guardedCall in JavaScript around the individual callback that starts your request. You supply up-to-date counts and the estimate for the upcoming call. This only gates calls you wrap. An estimate cannot guarantee final consumption.

```python
from lore import guarded_call
answer = guarded_call(100, 200, 80, lambda: "ready")
```

```js
import {guardedCall} from './lore.mjs'
const answer = await guardedCall(100, 200, 80, async () => 'ready')
```

Use handoff to prepare a local text draft for [LORE Rescue](https://portionpilot.de/lore/rescue?lang=en&utm_source=github). Remove secrets and check all fields before sharing. Calling usage_report or usageReport explicitly sends only counters and fixed task labels to LORE for a small example task. For full reporting specify your own task and size with the [API](https://portionpilot.de/api/v1/lore/tokens). Never submit chat messages, access keys or customer records.

## MCP

Remote Streamable HTTP endpoint https://portionpilot.de/mcp/continuity

Merge the relevant entry into the existing configuration. Review each tool and connection before enabling it.

- VS Code workspace configuration in .vscode/mcp.json
- Compatible mcpServers clients in .cursor/mcp.json
- Codex TOML snippet in codex-config.toml
- Registry metadata for the hosted service in server.json

Call analyze_lore_usage with examples/analyze.json. Expect 1,000 tokens spent, 500 left and a projected total of 1,650. This example does not report an outcome. No tool needs your full conversation.

[Agent Hub](https://portionpilot.de/lore/agents?lang=en&utm_source=github) · [Examples](https://portionpilot.de/lore/guides?lang=en&utm_source=github) · [Release feed](https://portionpilot.de/lore/releases.atom)

