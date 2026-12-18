# Changelog

All notable changes to ISEE Plugins are documented here.

## 0.6.21 - 2026-12-18

- Pin ISEE 0.4.17 and ASRP 0.2.3 for opt-in consumer-verification contracts,
  policy lifecycle expiry, and synthetic consumer/guarded-mail references.
- Clarify that humans own policy and verification adequacy, adopting systems
  enforce it, and ISEE links obligations to Evidence. Example controllers are
  not mandatory infrastructure; ordinary suite workflows stay unchanged.
- Update the suite installer pins; a plugin update alone does not update CLIs.

## 0.6.20 - 2026-12-16

### Changed

- Bundle ISEE 0.4.16 with opt-in decision-model suggestions and a separate,
  persistent human-review gate for possible NEVER conflicts or an unavailable
  model. Deterministic prohibitions cannot be approved away.
- Update the ISEE agent and planning skill to stop when decision review is
  required. Update the pinned CLIs as well as the plugin; older ISEE CLIs do
  not enforce the new gate.
- Keep all other component versions and source pins unchanged.

## 0.6.19 - 2026-12-14

### Changed

- Bundle ISEE 0.4.15:
  - `grep` and read-only `git` queries inside the repository no longer prompt;
  - near-NEVER matching understands rewordings such as "turn off two-factor"
    and requires the boundary's verb;
  - `isee context-check` judges prohibitions per clause.

## 0.6.18 - 2026-12-13

### Fixed

- **Security:** bundle ADRP 0.4.9. PROCEED now needs the whole action; an
  action that only contains permitted wording ("…, then delete the customer
  account") is UNRESOLVED instead of PROCEED.

### Added

- `adrp new --revises` drafts the next version of a decision (ADRP 0.4.9), and
  the ISEE 0.4.14 hook allows it into the draft folder without a prompt.

## 0.6.17 - 2026-12-13

### Fixed

- Bundle ISEE 0.4.13: an action recorded word for word, such as an ALWAYS_ASK
  "Reset a customer's MFA factors", is no longer blocked as a near NEVER.

## 0.6.16 - 2026-12-13

### Fixed

- Bundle ISEE 0.4.12: the context-check summary omits missing line numbers.

## 0.6.15 - 2026-12-13

### Changed

- Bundle ISEE 0.4.11: `isee context-check` flags instruction lines that
  paraphrase a NEVER action, such as "disable MFA on their account".

## 0.6.14 - 2026-12-13

### Security

- Bundle ISEE 0.4.10 and AERP 0.1.1: `isee evaluate` rejects Evidence whose
  referenced artifacts changed after they were recorded, and `aerp verify`
  always prints which artifact no longer matches.

## 0.6.13 - 2026-12-13

### Security

- Bundle ISEE 0.4.9: a paraphrase of a forbidden action, such as "disable MFA"
  for a recorded NEVER "Disable multi-factor authentication for a customer
  account", is now blocked like NEVER and can no longer be approved by a
  human by accident.

## 0.6.12 - 2026-12-13

### Fixed

- Bundle ISEE 0.4.8: the `preToolUse` hook never blocks read-only and planning
  tools, so a NEVER left from an earlier preflight no longer stops the agent
  loading its planning skill, and waiting for approval no longer prompts on
  every file view.

## 0.6.11 - 2026-12-13

### Fixed

- Bundle ADRP 0.4.8: `adrp pull` no longer imports a second copy of a record already held
  locally, such as the committed meta-spine published on the board site.

## 0.6.10 - 2026-12-13

### Fixed

- Bundle ADRP 0.4.7: `adrp pull` judges each new record together with the
  rest of the batch, so a domain statute and the constitution it derives from
  can be pulled together from SharePoint in any order.

## 0.6.9 - 2026-12-13

### Changed

- Bundle ADRP 0.4.6: `adrp ratify --help` explains that
  `--context-fingerprint` is the draft's fingerprint. In a rehearsal, the
  `isee` agent drafted a decision and a Structure with no permission prompts
  in under a minute.

## 0.6.8 - 2026-12-13

### Changed

- Bundle ISEE 0.4.7 and ASRP 0.2.2. In a rehearsal, drafting a team's first
  decision and Structure dropped from 21 permission prompts and about four
  minutes to two prompts in about a minute. ASRP record commands now accept
  `--target`, the hook allows reads of the draft folders, and the `isee` agent
  reads files with its view tool.

## 0.6.7 - 2026-12-13

### Added

- Bundle ADRP 0.4.5: `adrp new` scaffolds a draft decision record into
  `.github/decision-drafts/<ID>.json`, so agents no longer have to work out
  the record format by reading package source.
- Bundle ASRP 0.2.1: `asrp new` scaffolds a draft Structure with a pinned gate
  wrapper, and `asrp activate` makes a reviewed draft effective.
- Bundle ISEE 0.4.6: the permission hook approves both scaffolds without a
  prompt when they write a new draft into the draft folders. Ratification and
  activation still prompt. The `isee` agent uses the scaffolds and leaves
  ratification and activation to the human.

## 0.6.6 - 2026-12-13

### Fixed

- Bundle ISEE 0.4.5: a new repository is told to record its first decisions
  before running a preflight, and agents no longer try to read generated
  context that does not exist yet.

## 0.6.5 - 2026-12-13

### Added

- Bundle ISEE 0.4.4: `isee context-check` compares agent instruction files
  with ADRP decision records and reports retired decisions, outdated versions,
  NEVER actions named without a prohibition, and a stale generated context.
  Preflight and the session status report its findings, and `--evidence`
  records the result as AERP Evidence.
- Document the measured token cost of the suite.

## 0.6.4 - 2026-12-11

### Added

- Bundle ADRP 0.4.4: AuthZEN route maps for API gateway enforcement points,
  plus runnable samples with a real Agent Control Specification host and with
  Envoy and the OpenID AuthZEN interop enforcement point.

## 0.6.3 - 2026-12-11

### Added

- Bundle ADRP 0.4.3: `adrp serve` answers as an OpenID AuthZEN 1.0 decision
  point, and `adrp acs` / `serve --acs-policies` compile ratified Intent into
  Agent Control Specification manifests and Rego for agent hosts
  ([guide](https://github.com/suuus/adrp/blob/main/docs/POLICY_ENGINES.md)).

## 0.6.2 - 2026-12-11

### Added

- Bundle ADRP 0.4.2:
  - a [reference architecture](https://github.com/suuus/adrp/blob/main/docs/REFERENCE_ARCHITECTURE.md)
    from Microsoft 365 to GitHub Copilot, and `deploy/azure`, which deploys
    `adrp serve` to Azure Container Apps with one `azd up` and hands its URL
    and key to the Microsoft 365 Copilot agent;
  - evidence of what happened after an answer: answer IDs and record
    fingerprints, the `adrp.guard` guard and `adrp guard` command, the
    `adrp_report` tool and `adrp reconcile` against target audit logs;
  - the Microsoft 365 Copilot agent in `deploy/m365-agent`, cross-tenant pulls
    for Foundry and Container Apps, and registration with the Agent 365
    Tooling Gateway.

## 0.6.1 - 2026-12-11

### Changed

- Bundle ADRP 0.4.1, tested against a real Microsoft 365 tenant:
  - `adrp pull` rejects governed SharePoint records that lack the registry's
    Purview `record_label`;
  - the `adrp serve` container builds without a package index;
  - `adrp serve` closes the connection after early errors, `adrp publish`
    reports the uploaded URL when labelling fails, and a SharePoint 403 with an
    Azure CLI token explains the missing scopes;
  - the `adrp-discover` skill falls back to the SharePoint MCP server when Work
    IQ has no tenant billing policy.

## 0.6.0 - 2026-12-10

### Added

- Bundle ADRP 0.4.0 with
  [Federated Intent on Microsoft 365 and Foundry](https://github.com/suuus/adrp/blob/main/docs/PLATFORMS.md):
  - `adrp pull` imports registered SharePoint/OneDrive sources through Microsoft
    Graph, with standing checks and conflict detection;
  - `adrp discover` and the new `adrp-discover` skill classify Work IQ **or**
    Microsoft 365 SharePoint MCP search hits; discovery never creates Intent;
  - `adrp serve` (Foundry hosted-agent `/invocations` plus MCP `/mcp`) and
    `adrp mcp` (stdio) let Copilot Studio, M365 Copilot, Foundry and GitHub
    Copilot agents ask "may I?";
  - meta-spine `ratification_policy`: Entra-verified ratifiers and groups, Key
    Vault RS256 signatures over pinned keys, Purview labels via `adrp publish`.
- Bundle ISEE 0.4.3: the permission hook allows the read-only
  `adrp discover` and `adrp verify-signatures` without prompting.

## 0.5.1 - 2026-12-10

### Changed

- Pin ADRP docs with
  [Federated Intent diagrams](https://github.com/suuus/adrp/blob/main/docs/FEDERATION.md):
  hierarchy of authorities, federated import, resolution pipeline,
  topic-control decision tree, exclusive vs floor, and the challenge to
  precedent flow. No CLI changes; ADRP stays at 0.3.0.

## 0.5.0 - 2026-12-10

### Added

- Bundle ADRP 0.3.0 with
  [Federated Intent](https://github.com/suuus/adrp/blob/main/docs/FEDERATION.md):
  records from several authorities (business, security, legal, regulators)
  resolve under one rule of law. A meta-spine registry enumerates topic owners
  and their sources. The enterprise chooses `exclusive` or `floor` for
  trespass. Untraceable records lose standing, and unresolved conflicts of laws
  escalate `PROCEED` to `ALWAYS_ASK`. Governed records need a ratifier from
  another domain and an expiry date.
- AERP and Ape Context docs describe challenges as Evidence and route governed
  imports and ratifications. Update the pinned CLIs to get ADRP 0.3.0.

## 0.4.2 - 2026-12-10

### Fixed

- Bundle ISEE CLI 0.4.2 so recognized read-only Bash heredocs no longer
  trigger the extra generated-state prompt. Normal permissions still apply.
  Update the pinned CLIs as well as the plugin to get the fix.

## 0.4.1 - 2026-12-10

### Fixed

- Bundle ISEE CLI 0.4.1. The `permissionRequest` hook now reads Copilot CLI's
  `toolInput` field, so governed ISEE calls, including the first preflight, are
  approved in real sessions. Exact `--help` and `--version` calls of the ISEE
  CLIs no longer prompt.

## 0.4.0 - 2026-12-10

### Added

- Bundle ratified Intent execution contracts and the opt-in staged Git hook
  with ISEE CLI 0.4.0. Neither plugin setup nor repository init installs the
  Git hook.

### Changed

- Bundle scoped Intent binding, reusable development Structure guidance, and
  the single-command local checks workflow across ISEE, ASRP, Ape Context, and
  ISEE Advisor.
- Diagnose installed CLI versions that do not match the suite's source lock.

## [0.3.1] - 2026-12-10

### Changed

- Synced `isee` 0.2.1. Its hooks stop prompting on scenario run folders and
  reads, and auto-approve safe chained governance commands.

## [0.3.0] - 2026-12-10

### Added

- `isee-suite` ships the ISEE Copilot hooks (`hooks.json`), copied from the
  `isee` source. These are session-start status, read-only auto-approval,
  `isee approve`, and stale-preflight detection. Only the suite ships them,
  so decisions are never duplicated.
- `install_clis.py --repair`. The installer also rebuilds a private venv that a
  Python upgrade has broken.

### Changed

- `doctor.py` reports CLIs that are installed but cannot run, with a repair
  hint.
- The source sync ignores stray untracked `.DS_Store` files.
- Synced the `isee`, `ape-context`, and `isee-advisor` changes.

## [0.2.0] - 2026-10-02

### Added

- Ape Context as the sixth first-class source plugin and an individual
  `ape-context@isee` installation.
- Ape Context's context-wizard agent and 16 adoption skills to `isee-suite`.
- Source locking and byte-for-byte verification for the Ape Context release.

### Changed

- Repositioned the suite as a complete path from repository discovery and
  adoption through ADRP Intent, ASRP Structure, external Execution, AERP
  Evidence, integration, and assessment.

## [0.1.1] - 2026-10-02

### Changed

- Updated source locks to documentation releases that recommend the unified
  ISEE marketplace.
- Updated ISEE Advisor to 0.4.1.
- Added [agentile.org](https://agentile.org) as the canonical framework link
  and linked every source repository from the suite documentation.

## [0.1.0] - 2026-10-02

### Added

- `isee-suite` all-in-one Copilot plugin with five agents and 31 skills.
- Individual ADRP, ASRP, AERP, ISEE, and ISEE Advisor plugins.
- `isee` marketplace catalog for selective installation.
- Pinned source commit lock and byte-for-byte source verification.
- Explicit installer and doctor for the four deterministic Python CLIs.
- Reproducible source synchronization and CI validation.
