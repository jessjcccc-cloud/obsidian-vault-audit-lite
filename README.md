# obsidian-vault-audit-lite

Free, open-source (MIT) pure Python 3 standard-library broken `[[wikilink]]` & `#tag` auditor for local Obsidian vaults. Zero `pip install`, zero cloud sync, zero API keys.

## Quick Start

```bash
python3 vault_audit_lite.py sample_vault
```

Example output on the included `sample_vault/`:

```text
Scanned 2 notes | Broken wikilinks: 3 | Top tags: {'ship': 2, 'release': 1, 'blocked': 1}
  [BROKEN] Project_Offline_CLI_Suite.md -> [[Revenue_2026_12]]
  [BROKEN] Project_Offline_CLI_Suite.md -> [[Pricing_Experiment_2027]]
  [BROKEN] Release_v1_4_Launch.md -> [[Indie_Ops_Home]]
```

Run tests:

```bash
python3 -m unittest discover -s tests -v
```

## Upgrade to the Complete Offline Obsidian Ops Vault + CLI

Want the full ready-to-open Obsidian vault (`00-Dashboard/` through `05-Ideas-Content/` + `99-Templates/` + `.obsidian/app.json`) plus the full offline Python CLI (`audit-links` with orphan detection & missing frontmatter checks, `weekly-digest` with exact `Decimal` revenue & shipped/blocker summaries, and `release-checklist` Markdown/JSON exports)?

- **Obsidian Indie Dev & Creator Ops Vault + Offline Sync CLI v1.0** ($19 Early-Bird · Regular $29):
  https://jess-dev-tools.myshoppex.io/product/obsidian-indie-dev-creator-ops-vault-offline-sync-cli-v1-0-early-bird-19-value-29
- **All-Access Complete Mega Bundle v2.0** (All offline Python suites, n8n workflows, AI Coding pack, Shorts Studio, Crypto 1099-DA & DAC8 checker — $129 · Value $397 · Save 68%):
  https://jess-dev-tools.myshoppex.io/product/all-access-complete-mega-bundle-v2-0-every-offline-tool-n8n-workflow-129-value-397-save-68
- Full catalog: https://jessjcccc-cloud.github.io/
