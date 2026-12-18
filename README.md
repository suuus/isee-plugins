# ISEE Plugins

Install the complete **Intent → Structure → Execution → Evidence** operating
system for GitHub Copilot CLI from one repository.

ISEE is the operating framework for AI-native engineering teams. Read the
framework overview at [agentile.org](https://agentile.org).

## Installation

Register the marketplace and install the complete suite:

```bash
copilot plugin marketplace add suuus/isee-plugins
copilot plugin install isee-suite@isee
```

Then select `/agent isee`.

The suite includes:

- `ape-context` — repository discovery and ISEE adoption bootstrap;
- `isee` — umbrella workflow for regular Copilot sessions and agentic flows;
- `adrp` — durable, human-ratified Intent;
- `asrp` — Structure records and execution manifests;
- `aerp` — durable, verifiable Evidence;
- `isee-advisor` — maturity, conformance, and drift assessment;
- `isee-setup` — explicit CLI installation and diagnostics.

Browse all available plugins:

```bash
copilot plugin marketplace add suuus/isee-plugins
copilot plugin marketplace browse isee
```

Or install only what you need:

```bash
copilot plugin install adrp@isee
copilot plugin install asrp@isee
copilot plugin install aerp@isee
copilot plugin install isee@isee
copilot plugin install isee-advisor@isee
copilot plugin install ape-context@isee
```

Do not install `isee-suite` together with its individual component plugins;
that would load duplicate agent and skill names.

Only `isee-suite` ships the ISEE Copilot hooks. They show the ISEE status at
session start, auto-approve routine read-only ISEE commands and evidence
writes. A standalone `isee run` handles declared local checks and Evidence;
it stops for one `isee approve` only when the current plan requires it.
If you install only `isee@isee`, run `isee init` in a repository to get the same
hooks as `.github/hooks/isee.json`.

Direct installation with `copilot plugin install suuus/isee-plugins` is
currently supported by Copilot CLI, but direct repository installs are
deprecated. The marketplace route above is the durable installation path.

## Deterministic CLIs

The plugin provides Copilot agents and skills immediately. The deterministic
Python CLIs remain explicit executables because installing a plugin must not
silently modify the user's machine.

Ask Copilot to use `isee-setup`, or run:

```bash
python scripts/doctor.py
python scripts/install_clis.py --dry-run
python scripts/install_clis.py
```

The installer:

- uses the exact published commits in `sources.lock.json`;
- creates `~/.local/share/isee/venv`;
- links `adrp`, `asrp`, `aerp`, and `isee` into `~/.local/bin`;
- refuses to replace unrelated existing commands;
- rebuilds the venv when a Python upgrade has broken it (`--repair` forces
  this). `doctor.py` reports broken commands and flags versions that differ
  from the suite's pins. Updating the plugin alone does not update the CLIs.

While the CLIs are missing or broken, the ISEE hooks stay inactive and normal
Copilot permission prompts apply.

ISEE 0.4.16 adds optional decision-model suggestions and a separate persistent
`--decision-review` gate. Both are off by default. The gate requires human
review of a possible NEVER conflict or an unavailable model; it cannot approve
actions or override deterministic prohibitions. Update every ISEE CLI used by
your hooks as well as the plugin before enabling it. Model calls send scoped
governance data to Copilot, and local hooks are not a security boundary. See
the [opt-in setup, privacy and limitations](https://github.com/suuus/isee/blob/v0.4.16/docs/REGULAR_COPILOT.md#decision-model-shadow-mode).

ISEE 0.4.17 and ASRP 0.2.3 add an optional
[consumer-verification contract](https://github.com/suuus/isee/blob/v0.4.17/docs/CONSUMER_VERIFICATION.md).
Humans decide the rules and adequate verification; adopting systems enforce
them. The suite links those obligations to Evidence. Its example controller is
not mandatory infrastructure, and existing platform checks can fulfill the
contract. Update the CLIs through `isee-setup` as well as updating the plugin.

ADRP 0.3.0 adds optional
[Federated Intent](https://github.com/suuus/adrp/blob/main/docs/FEDERATION.md),
so decision records from several authorities resolve under one registry and
rule of law. Records without a governance block behave as before.

ADRP 0.4.0 connects that federation to
[Microsoft 365 and Foundry](https://github.com/suuus/adrp/blob/main/docs/PLATFORMS.md):
pull records from registered SharePoint libraries, discover them with Work IQ
or the Microsoft 365 SharePoint MCP server, serve resolution to Foundry,
Copilot Studio and M365 Copilot agents over MCP, and ratify with Entra,
Key Vault and Purview.

ADRP 0.4.1 has been run against a real Microsoft 365 tenant. `adrp pull` now
refuses governed records that lack the registry's Purview record label, and the
`adrp serve` container builds without a package index. Work IQ discovery needs
a tenant pay-as-you-go billing policy; the SharePoint MCP server works without
one.

The ADRP repository also ships a
[Microsoft 365 Copilot agent](https://github.com/suuus/adrp/tree/main/deploy/m365-agent)
that calls `adrp serve` over MCP, so people ask "may I?" in Microsoft 365 Copilot
and get the same answer as the agents in Foundry and GitHub Copilot. Through the
Agent 365 Tooling Gateway, `adrp serve` can also be registered as a
bring-your-own MCP server, so admins approve or block it in the Microsoft 365
admin center and Defender logs every call from Copilot Studio, VS Code, Claude
Code and GitHub Copilot CLI.

ADRP 0.4.2 adds a
[reference architecture](https://github.com/suuus/adrp/blob/main/docs/REFERENCE_ARCHITECTURE.md)
from Microsoft 365 to GitHub Copilot, a one-command `azd up` deployment of
`adrp serve` to Azure Container Apps, and evidence of whether each answer was
honoured: a guard for code agents, `adrp_report` for declarative agents and
`adrp reconcile` against the target system's audit log.

ADRP 0.4.3 puts the same answer behind the policy engines you already run: an
OpenID AuthZEN 1.0 decision point, and Agent Control Specification policies
compiled from ratified Intent
([guide](https://github.com/suuus/adrp/blob/main/docs/POLICY_ENGINES.md)).
ADRP 0.4.4 adds route maps for API gateways and runnable samples: a real ACS
agent host, and Envoy with the AuthZEN working group's interop enforcement
point, both against a deployed service.

ISEE CLI 0.4.3 also lets the read-only `adrp discover` and
`adrp verify-signatures` run without a prompt. ISEE CLI 0.4.2 removes an extra state-protection prompt for
[recognized read-only Bash heredocs](https://github.com/suuus/isee/blob/main/docs/REGULAR_COPILOT.md#copilot-hook-prompts).
Copilot's normal tool permissions and ISEE's autonomy checks still apply.

### Opt-in Git pre-commit checks

The separate Git hook, **The Hook**, requires ISEE CLI 0.4.0 or later.
Update both the marketplace plugin and its pinned CLIs to get the new workflow.
With a CLI that supports `isee git-hook --help`, run `isee git-hook install`
in each repository where you want staged checks. It uses a current authorized
preflight, never grants approval, and does not replace existing hooks. Run
`isee git-hook uninstall` to opt out, or call `isee git-hook check` from your
existing hook manager. Neither plugin installation nor `isee init` enables it.
Keep required PR checks; a local hook can be bypassed.
See the [staged-check setup and limitations](https://github.com/suuus/isee/blob/main/docs/REGULAR_COPILOT.md#opt-in-to-the-hook).

## First repository

After the CLIs are available:

```bash
isee init
isee doctor
isee status --summary
```

For regular Copilot:

```text
@.github/isee/context.md
@.github/isee/execution-manifest.json

Implement the requested change.
```

For the full workflow, use `/agent isee`.

Prefer one confirmed `repository-development` entry point and reusable
checks for ordinary work. Preflight binds active Intent for the recorded
scope, so a new routine rule does not require a Structure edit. Keep exact
Structure pins only for deliberate implementation dependencies.

With execution contracts, ratified ADRP Intent names
the reusable gate and Evidence obligations, and ASRP defines them. An
authorized change within existing approvals does not need another approval.
Resolve missing or unmatched control mappings in Intent or Structure before
executing; approval cannot override them.

To check that `AGENTS.md`, Copilot instructions, agents, prompts and skills
don't contradict the decision records, run `isee context-check --summary`. It
reports references to retired decisions or older versions, and lines that name
a NEVER action without prohibiting it. It reads files only and needs no model.

## Product boundaries

- [ADRP](https://github.com/suuus/adrp) owns Intent.
- [ASRP](https://github.com/suuus/asrp) owns Structure.
- General work execution stays external; ISEE can run manifest-declared
  local checks and capture verified Evidence in one command.
- [AERP](https://github.com/suuus/aerp) owns Evidence.
- [Ape Context](https://github.com/suuus/ape-context) discovers and assembles
  repository context, then orchestrates ADRP, ASRP, and AERP handoffs.
- [ISEE](https://github.com/suuus/isee) integrates preflight, Copilot
  projection, and Evidence evaluation.
- [ISEE Advisor](https://github.com/suuus/isee-advisor) assesses maturity and
  conformance; it does not execute changes.

## Reproducibility

`sources.lock.json` records the exact commit and plugin version for each source
project. Maintainers update the bundle with:

```bash
python scripts/sync_sources.py
python scripts/validate.py
```

Before publishing, maintainers can assemble a local plugin preview with
`python scripts/sync_sources.py --preview-dir /path/to/new-preview`. It
uses the source working trees and local CLIs without changing published
locks or installing anything. The preview does not include the installer.

The suite is a distribution layer. The profile schemas, CLIs, and normative
documentation remain owned by their source repositories.
