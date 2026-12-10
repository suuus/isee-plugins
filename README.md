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
writes, and ask for one `isee approve` instead of prompting on every tool call.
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
  this). `doctor.py` reports such commands as installed but unhealthy.

While the CLIs are missing or broken, the ISEE hooks stay inactive and normal
Copilot permission prompts apply.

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

## Product boundaries

- [ADRP](https://github.com/suuus/adrp) owns Intent.
- [ASRP](https://github.com/suuus/asrp) owns Structure.
- Execution stays external.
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

The suite is a distribution layer. The profile schemas, CLIs, and normative
documentation remain owned by their source repositories.
