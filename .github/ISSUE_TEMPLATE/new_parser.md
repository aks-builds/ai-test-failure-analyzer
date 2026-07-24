---
name: New framework parser
about: Request or propose a parser for a new test framework
title: "Parser: [framework name]"
labels: "enhancement, good first issue, new-parser"
---

## Framework

- Name:
- Language:
- Result format: <!-- JSON / XML / other -->

## Sample output

<!-- Paste a small sample of the framework's test result output here -->

```
```

## Expected behavior

<!-- What should the analyzer extract from this format? -->

## Resources

<!-- Links to the framework's docs, result schema, etc. -->

## Checklist (for implementers)

- [ ] Parser class in `analyzer/parsers/`
- [ ] Register in `analyzer/parsers/registry.py`
- [ ] Add test fixture in `tests/fixtures/`
- [ ] Add test in `tests/analyzer/test_parsers.py`
- [ ] Update framework count in README.md
