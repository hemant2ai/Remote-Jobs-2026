# Contributing to Remote Jobs Hub 2026

Thank you for helping expand this centralized remote jobs directory!

## Ways to Contribute

1. **Suggest a Remote Company (No Git Needed):** Use the [Suggest Remote Company Issue Form](https://github.com/hemant2ai/Remote-Jobs-2026/issues/new/choose).
2. **Pull Request:**
   - Add the company to `companies.csv` (`Company,Category,ATS Source,Open Remote Roles,Career Link`).
   - If the company uses a public Greenhouse or Ashby board, add its slug to `sources.json` so jobs sync automatically.
   - Run validation before opening your PR:

```bash
python updater.py --no-sync
python -m unittest discover -s tests -v
```
