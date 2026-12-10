# Resume Section Structure Linter | ATS Document Quality

**GOVIND AI LABS — Govind Singh Kushwah**

Lint fictional resume section metadata for missing, empty, repeated and nonstandard headings.

Independent AI-assisted Python 3.10+ standard-library prototype. No upstream source, data, model weights or assets copied. No external services.

## Run

```sh
python section_lint.py examples/input.json
python -m unittest discover -s tests -v
```

## Evidence

11 local unit tests passed on Python 3.13.5. Synthetic CLI fixture executed successfully. See TEST_REPORT.txt and examples/output.json. Remote CI not executed.

## Scope and limitations

Checks supplied heading labels and word counts only. No resume parsing, ATS compatibility guarantees, applicant ranking, or personal data. Section expectations are configurable only by editing the source.

## Research references and license

- [srbhr/Resume-Matcher](https://github.com/srbhr/Resume-Matcher) — reported license: Apache-2.0; conceptual research reference only.
- [srijansundaram/ResuMate](https://github.com/srijansundaram/ResuMate) — reported license: MIT; conceptual research reference only.
- [VeriWorkly/ats-engine](https://github.com/VeriWorkly/ats-engine) — reported license: MIT; conceptual research reference only.
- [MenjliAymen/resume-parser](https://github.com/MenjliAymen/resume-parser) — reported license: MIT; conceptual research reference only.

Original contribution: MIT, as authorized by the repository owner. Upstream licenses and attribution remain unchanged.


## Discoverability

Lint fictional resume section metadata for missing, empty, repeated and nonstandard headings. Offline document validation, not candidate scoring.

Topics: resume, ats, document-quality, linting, python, resume-parser, resume-validation, hrtech, document-processing, govind-ai-labs, open-source.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
