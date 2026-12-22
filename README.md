# Guernot Exantus — Professional portfolio

[English portfolio](https://guernot.github.io/) · [Portfolio en français](https://guernot.github.io/fr.html) · [GitHub profile](https://github.com/Guernot)

A bilingual static portfolio for Revenue Operations, FP&A, Business Intelligence and AI-enabled business automation. Each case links to its public project repository, working demonstration (where available), and documented methodology.

All quantitative examples are results from independently generated fictional demonstration datasets, not actual business outcomes. Oblidia is represented by its public technical showcase only.

## Maintain and verify

```sh
python3 tools/build.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8000
```

Edit `projects.json` and `tools/build.py` to update the bilingual pages. No third-party frontend dependencies, forms, cookies, analytics, tracking scripts, or backend. The portfolio itself contains no proprietary code or confidential datasets.
