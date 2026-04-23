# Laws of Software Engineering Skill

An agent-independent skill for applying the Laws of Software Engineering corpus to architecture reviews, planning tradeoffs, incident analysis, team design, quality work, scaling decisions, and engineering strategy.

Repository: `yashdhanore/lawsofsoftwareengineering-skills`

## Install

```bash
npx skills add yashdhanore/lawsofsoftwareengineering-skills --skill laws-of-software-engineering
```

List available skills in the repo:

```bash
npx skills add yashdhanore/lawsofsoftwareengineering-skills --list
```

Install directly from a full GitHub URL:

```bash
npx skills add https://github.com/yashdhanore/lawsofsoftwareengineering-skills --skill laws-of-software-engineering
```

Install from a local checkout while developing:

```bash
npx skills add /path/to/lawsofengineering --skill laws-of-software-engineering
```

## Repository Layout

- `skills/laws-of-software-engineering/SKILL.md`: portable skill instructions
- `skills/laws-of-software-engineering/scripts/laws_api.py`: live corpus search and inspection helper
- `skills/laws-of-software-engineering/references/`: compact offline catalog and selection guides

The `npx skills` CLI discovers skills in `skills/`, so the repository is structured to work without additional setup.

## Source Model

The skill is designed around the public source surfaces at `lawsofsoftwareengineering.com`, especially:

- `https://lawsofsoftwareengineering.com/api.json`
- `https://lawsofsoftwareengineering.com/laws/<slug>/`
- `https://lawsofsoftwareengineering.com/laws/<slug>/index.md`

It does not bundle the full text of the website. Instead it ships a compact offline catalog and fetches the current canonical law details when needed.

## License Note

The skill code and repository scaffolding are licensed under the repository `LICENSE`.

The underlying Laws of Software Engineering content, site, and canonical law pages remain attributable to Dr. Milan Milanović and the source site. This repository links to and retrieves that source material rather than republishing the full corpus.
