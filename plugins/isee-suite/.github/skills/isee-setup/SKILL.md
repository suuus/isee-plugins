---
name: isee-setup
description: |
  Set up or diagnose the complete ISEE toolchain after installing the isee-suite plugin.

  USE FOR: install ISEE CLIs, check ISEE installation, initialize ISEE in a repository, explain plugin setup.

  DO NOT USE FOR: silently installing software, running deployments, approving decisions, or fabricating Evidence.
user-invocable: true
---

# Set Up ISEE

Use the installed suite for Copilot guidance immediately. The deterministic
`adrp`, `asrp`, `aerp`, and `isee` CLIs are separate executables.

## Procedure

1. Resolve paths relative to this `SKILL.md` and run
   `python scripts/doctor.py`. If checking versions manually, compare each
   command's `--version` with the corresponding entry in `sources.lock.json`.
2. If tools are missing, unhealthy, or differ from the suite's pinned
   versions, explain that installation changes the user's machine and request
   explicit approval. A plugin update alone does not update its CLIs.
3. After approval, run the skill-local `python scripts/install_clis.py`. It
   creates a private virtual environment under `~/.local/share/isee` and links
   commands into `~/.local/bin` without replacing unrelated existing commands.
   It rebuilds a venv that no longer runs; `--repair` forces a rebuild.
4. Run the doctor again.
5. For a repository, use `isee init`, then explain the generated files before
   running any preflight. `isee init` also writes `.github/hooks/isee.json`,
   which takes effect once the folder is trusted.
6. In onboarding, prefer a confirmed `repository-development` entry point
   and reusable existing checks. Scope Intent in ADRP; don't ask developers
   to add a Structure pin for each rule. Use the `isee-plan` and
   `isee-execute` skills for actual work, not a separate setup preflight.

## Hooks

The suite ships Copilot hooks that inject the ISEE status at session start,
auto-approve routine read-only ISEE commands and evidence writes, and route
`ALWAYS_ASK`/`UNRESOLVED` work to a single `isee approve`. They call the `isee`
CLI. When it is missing or broken, the hooks stay inactive and Copilot's
normal permission prompts apply, so fixing the CLI restores the smoother flow.

The optional Git pre-commit hook is separate. Neither setup nor `isee init`
installs it. If asked about it, check `isee git-hook --help`; with a CLI that
supports it, the developer can run `isee git-hook install` in the repository
or add `isee git-hook check` to an existing hook manager. If it isn't supported
by the pinned CLI, report that rather than silently switching versions.

## Boundaries

- Plugin installation loads agents and skills; it does not silently install
  Python packages.
- CLI installation is pinned to `sources.lock.json`.
- Use `isee run` for manifest-declared local checks, capture, and evaluation.
  Ordinary work execution and deployment are still external.
