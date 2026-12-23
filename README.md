# Scientific Workflows in Microsoft Agent Framework

<h3 align="right">Colby T. Ford, Ph.D.</h3>

This repository demonstrates scientific workflows using the Microsoft Agent Framework.

For this demo, select an idea from [Claude Conjectures](https://conjectures.claude.com/) and assign 1-8 research agents to work on it concurrently. Microsoft Agent Framework's `ConcurrentBuilder` fans out the selected conjecture to teams of two or more; its aggregation step invokes an additional Foundry-backed coordinator to synthesize the reports. A single-researcher team uses a direct workflow edge to synthesis. The output includes the brief and each individual agent's report.

These are local Agent Framework agents using `FoundryChatClient` to call a model in Microsoft Foundry, not pre-created or independently deployed Foundry agents. `--agents` counts researchers; the coordinator adds one more agent/model call. The default three researchers assess evidence, alternative explanations, and computational research questions. Additional agents address literature questions, feasibility, safety, reproducibility, and prioritization, respectively.

## Setup and run

Requires Python 3.11+, Azure CLI, a Microsoft Foundry project with Agent Service V2 support, a model deployment, and permission to access that project/deployment.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
az login
export FOUNDRY_PROJECT_ENDPOINT="https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
export FOUNDRY_MODEL="YOUR-MODEL-DEPLOYMENT"

python research.py --list
python research.py --conjecture algal-modified-base --agents 3
python research.py --conjecture algal-modified-base --agents 5 \
  --question "Which uncertainties should a scientist investigate first?" > brief.md
```

Model calls incur charges. The application sends the selected conjecture, source summaries, question, and reports to Foundry. Do not supply sensitive material without authorization. Azure authentication and service failures are surfaced, not replaced by mock output. Listing the local catalog requires no Azure access.

## Pick another conjecture

Browse the catalog and add an entry to a local JSON list following the shape of [`examples/catalog.json`](examples/catalog.json). Use your own unique ID, a title, the claim, and source objects with unique IDs, HTTP(S) URLs, and evidence summaries. Then select it using `--catalog path/to/catalog.json --conjecture YOUR-ID`. Only supply material you are allowed to use.

There is no assumed catalog API or scraper. The bundled catalog has one illustrative entry, not the entire online catalog. URLs are citation metadata and are not fetched.

The catalog contains **unconfirmed conjectures**, not established findings. The agents should not claim to browse the catalog or search the literature when they work only with supplied material. References must be independently verified. Review the original sources, model output, and any safety, ethics, or institutional requirements before taking action.

Prompt instructions are not a security boundary. No tools execute experiments or fetch external evidence. The brief is a starting point for a scientist's review, not verified scientific advice, and agent consensus is not independent evidence.

## Example input

The [genetic codes category](https://conjectures.claude.com/genome-gazing/genetic-codes) includes a conjecture that genes of the alga *Emiliania huxleyi* may carry a modified base mainly on their sense strand. The catalog describes sequencing read errors as indirect evidence; the conjecture is not experimentally confirmed. The category page is a starting point, not the complete evidence for the claim.

## Local tests

```bash
python -m unittest discover -s tests -v
```

Tests exercise the actual framework workflow with a fake chat client; no Azure credentials, model calls, or network access are needed.
