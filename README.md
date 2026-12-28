# Scientific Workflows in Microsoft Agent Framework

<h3 align="right">Colby T. Ford, Ph.D.</h3>

This repository demonstrates scientific workflows using the Microsoft Agent Framework and accompanies [this](https://blog.colbyford.com/scaling-scientific-research-with-microsoft-agent-framework-and-tackling-claude-conjectures-3b3418a6329c) blog post.

For this demo, select an idea from [Claude Conjectures](https://conjectures.claude.com/) and assign 1-8 research agents to work on it using a selectable Microsoft Agent Framework orchestration. The output includes a synthesized brief and the researcher contributions.

These are local Agent Framework agents using `FoundryChatClient` to call a model in Microsoft Foundry, not pre-created or independently deployed Foundry agents. `--agents` counts researchers; an additional coordinator synthesizes their contributions. The default three researchers assess evidence, alternative explanations, and computational research questions. Additional agents address literature questions, feasibility, safety, reproducibility, and prioritization, respectively.

## Orchestration modes

Select a mode with `--orchestration`:

- `concurrent` (default): independent assessments in parallel, useful for an initial brief. A single researcher uses a direct workflow edge.
- `sequential`: researchers build on earlier written assessments in a fixed order. Tool calls and raw results stay within the researcher turn that produced them.
- `group_chat`: researchers discuss one another's work in round-robin order for two turns each; useful for a follow-up question. Each turn contributes one final assessment, regardless of how many tools the researcher calls.
- `handoff`: researchers delegate to later-numbered researchers using model tool calls. At least two researchers and a model that supports function calling are required; handoffs are one-way and autonomous turns are bounded.
- `magentic`: a manager plans and delegates work dynamically, subject to round and reset limits.

Group chat also requires at least two researchers. Handoff fails rather than producing a brief if no transfer occurs or the workflow pauses for user input; Magentic fails if its manager cannot finish within the limits. These modes can make more model calls and cost more than concurrent research. All modes treat earlier briefs and other agents' contributions as unverified context, not independent evidence.

## Setup and run

Requires Python 3.11+, Azure CLI, a Microsoft Foundry project with Agent Service V2 support, a model deployment, and permission to access that project/deployment.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

az login
export FOUNDRY_PROJECT_ENDPOINT="https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
export FOUNDRY_MODEL="YOUR-MODEL-DEPLOYMENT"

## Optional: enable an existing Foundry Toolbox in this project
export TOOLBOX_NAME="YOUR-TOOLBOX-NAME"

## See available conjectures
python research.py --list --catalog catalogs/catalog.json
```

## Example input

The [genetic codes category](https://conjectures.claude.com/genome-gazing/genetic-codes) includes a conjecture that genes of the alga *Emiliania huxleyi* may carry a modified base mainly on their sense strand. The catalog describes sequencing read errors as indirect evidence; the conjecture is not experimentally confirmed. The category page is a starting point, not the complete evidence for the claim. So, let's investigate this conjecture using the research agents.

```bash
## Perform an initial research briefing (with default concurrent orchestration)
python research.py --conjecture algal-modified-base --agents 3 --output outputs/brief.md

## Using the previous brief, have a group of researcher agents investigate.
python research.py --conjecture algal-modified-base --agents 5 --context outputs/brief.md \
  --orchestration group_chat \
  --question "Investigate each of the uncertainties mentioned in the brief" \
  --output outputs/investigation.md

## Make a shorter summary of the investigation using a sequential orchestration
python research.py --conjecture algal-modified-base --agents 3 --context outputs/investigation.md \
  --orchestration sequential \
  --question "Summarize the key findings and uncertainties" \
  --output outputs/summary.md
```

The `research.py` script fetches the selected conjecture's page, then sends its text, the catalog entry, the question, any previous context, and agent reports to Foundry.

- `--output` flag writes the Markdown output as well as printing it
- `--context` reads a previous brief as unverified background, not independent evidence.

Use different paths for input and output to preserve the earlier brief. Reuse the same conjecture ID for follow-up questions.

Progress messages appear on stderr, including page fetching, agent call starts and completions, synthesis, and a waiting message every 15 seconds while research is pending. Waiting messages confirm that the application is waiting, not that the model is making progress. The Markdown brief remains on stdout, so it can also be redirected to a file.

When `TOOLBOX_NAME` is set, the researchers, coordinator, and Magentic manager can use tools in that existing Foundry Toolbox. The signed-in identity needs access to the toolbox and its connected resources. The name must be a non-empty single URL path segment containing only letters, digits, `.`, `_`, `~`, or `-` (but not `.` or `..`). Unset it to run without tools. Toolbox connection errors stop the run.

> [!NOTE]
> The CLI uses MCP's legacy handshake because Foundry can negotiate MCP `2026-07-28` while returning an older `tools/list` response without `cacheScope`, `resultType`, and `ttlMs`. No Toolbox changes are needed.

For this example, **all discovered Toolbox tools are automatically approved locally**, overriding their Toolbox approval metadata, including for tools added later. Foundry permissions and server-side policies still apply. The CLI cannot grant OAuth consent. Complete any required consent in Foundry before running the example.


## Pick another conjecture

Browse the catalog and add an entry to a local JSON list following the shape of [`examples/catalog.json`](examples/catalog.json). Use your own unique ID, a title, the claim, the conjecture page's HTTP(S) `url`, and source objects with unique IDs, HTTP(S) URLs, and evidence summaries. Then select it using `--catalog path/to/catalog.json --conjecture YOUR-ID`. Only supply material you are allowed to use.

The bundled catalog contains a few examples, not the entire online catalog. The top-level `url` is fetched as source `[conjecture-page]`; individual source URLs are citation metadata and are not fetched. Older catalogs without a top-level URL continue to use their supplied summaries only. Fetch failures stop the run; the application does not silently substitute summaries for an unavailable page.

The catalog contains **unconfirmed conjectures**, not established findings. Fetching one page is not a literature search or experimental validation. References must be independently verified. Review the original sources, model output, and any safety, ethics, or institutional requirements before taking action.

Prompt instructions are not a security boundary. Without a Toolbox, the agents cannot browse beyond the page fetched by the application or execute experiments; with a Toolbox, their capabilities depend on its configured tools. The brief is a starting point for a scientist's review, not verified scientific advice, and agent consensus is not independent evidence.

## Local tests

Using the following command, this will test and exercise the actual framework workflow with a fake chat client; no Azure credentials, model calls, or network access are needed.

```bash
python -m unittest discover -s tests -v
```
