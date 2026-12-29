# claude-kit

A personal Claude plugin marketplace: ten third-party plugins in one place, so any account or machine can add
them with a single step. Each plugin stays in its author's repository; this repo only lists them, pinned to the
commit (or npm version) that was reviewed and test-installed.

## Add it

**Claude desktop app or claude.ai (any account):** Plugins → Add → Add marketplace → Add from a repository →
`alcheny/claude-kit` → Sync, then Add the plugins you want.

**Claude Code (any machine):**

```text
/plugin marketplace add alcheny/claude-kit
/plugin install diagram-design@claude-kit
```

Or from a terminal: `claude plugin marketplace add alcheny/claude-kit`, then
`claude plugin install <name>@claude-kit`.

**Automatically everywhere:** copy [`examples/settings.json`](examples/settings.json) into `~/.claude/settings.json`
(merge it with what is there), or keep it in a dotfiles repo. To give cloud sessions on a project the same plugins,
put it in that project's `.claude/settings.json`. Remove any line in `enabledPlugins` you don't want.

## What's in it

| Plugin | What it does | Extra setup | Always-on cost |
|---|---|---|---|
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | Editorial diagrams as HTML and SVG, in your brand | None | ~720 tokens |
| [humanizer](https://github.com/blader/humanizer) | Rewrites AI-sounding prose | None | ~240 |
| [impeccable](https://github.com/pbakaus/impeccable) | Design commands, critique, audit, anti-pattern detector | Run `/impeccable init` once per project | ~360 |
| [hallmark](https://github.com/nutlope/hallmark) | Page design with fifty themes and browser checks | None | ~100 |
| [taste](https://github.com/senlindesign/taste-skill) | Extracts a site's design taste into tokens | None | ~370 |
| [ponytail](https://github.com/DietrichGebert/ponytail) | Leaner code; review, audit, task-to-PR | Optional: `/plugin configure ponytail@claude-kit` | ~830 |
| [graphify](https://github.com/Graphify-Labs/graphify) | Codebase knowledge graph | `uv tool install graphifyy` | ~120 |
| [last30days](https://github.com/mvanhorn/last30days-skill) | Recent Reddit, X, YouTube and more on a topic | API keys for some sources | ~40 |
| [scrapling](https://github.com/D4Vinci/Scrapling) | Web scraping with the Scrapling library | `pip install "scrapling[ai]"` | ~150 |
| [rea](https://github.com/morluto/rea) | Reverse engineering of apps and binaries | Node.js; Ghidra or Hopper for native code | ~170 |

"Always-on cost" is what each plugin adds to every session's context before it is used, as reported by
`claude plugin details`. All ten together add about 3,100 tokens. Install only the ones you use.

## Before you enable them

- **They run with your permissions.** Skills are instructions Claude follows; several plugins also bring code that
  runs on your machine.
- **Some run automatically.** impeccable, ponytail, graphify and last30days include hooks: commands that run on
  session events such as start, prompt submit, tool use or stop. graphify and rea also start an MCP server.
- **Use them within their limits.** Scrapling can get past bot protection, which many sites' terms forbid. REA
  reverse engineers software; only analyse software you are allowed to.
- **Some overlap.** hallmark, impeccable and taste all do page design; expect them to compete if all three are on.

## How the listing works

[`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) points at each plugin's source:

- most use the author's GitHub repository, pinned to a commit `sha`
- impeccable is a subfolder of its repository (`git-subdir`, path `plugin`)
- taste and scrapling ship a skill but no plugin manifest, so their entries set `"strict": false` and the listing
  supplies the manifest; scrapling points at its `agent-skill` folder
- rea installs from npm, pinned to a version

Nothing is copied here. taste has no license, so linking to it is the only option; the others are MIT, Apache-2.0
or BSD-3-Clause.

## Keep it up to date

```bash
python3 scripts/bump.py              # list newer upstream versions, with a diff link for each
python3 scripts/bump.py --write humanizer   # move one pin after reading its diff
claude plugin validate .
```

Commit and push the new pin. Accounts that added the marketplace pick it up on their next marketplace update
(Claude Code: `/plugin marketplace update claude-kit`, or turn on auto-update in `/plugin` → Marketplaces).

## Verified

On 2026-12-29, with Claude Code 2.1.358, every plugin installed from this listing into a clean config, and
`claude plugin details` showed its skills loading. npm install scripts were disabled for that test.
