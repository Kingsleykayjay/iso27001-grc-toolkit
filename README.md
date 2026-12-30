# ISO 27001 GRC Toolkit

An independent educational portfolio project for Kingsley Nwosuagwu, inspired by a collaborative ISMS readiness training project in 2026. This new adaptation provides original, reusable governance and risk-management templates and an offline risk-register checker.

The original assessment was team coursework; this repository does not redistribute its documents, organizational details, findings, stakeholder names or scores. All worked examples are fictional. The software and scoring model are training aids, not an ISO audit or certification decision.

## What the toolkit covers

- Establishing the boundaries, objectives, ownership and evidence needs of an ISMS.
- Recording and prioritizing information security risks with a simple illustrative 5-by-5 model.
- Tracking gaps, potential controls, applicability decisions and corrective actions.
- Planning internal reviews and reporting progress without overstating assurance.

## Quick start

Python 3.10+; standard library only. Run from this repository:

```sh
python risk_review.py examples/fictional_risks.csv
python -m unittest discover -s tests -v
```

The checker validates the sample register and produces JSON containing individual risk scores and severity counts. It makes no network requests. It does not test control effectiveness, determine the scope of a real ISMS, calculate certification readiness or approve residual risk.

## Contents

| File | Purpose |
| --- | --- |
| [risk_review.py](risk_review.py) | Offline register validation and prioritization |
| [examples/fictional_risks.csv](examples/fictional_risks.csv) | Invented training records |
| [docs/risk-method.md](docs/risk-method.md) | Illustrative scoring criteria and limitations |
| [docs/isms-workflow.md](docs/isms-workflow.md) | ISMS planning and review workflow |
| [docs/fictional-case-study.md](docs/fictional-case-study.md) | Example review and follow-up |
| [templates/isms-charter.md](templates/isms-charter.md) | Charter and scope outline |
| [templates/risk-register.csv](templates/risk-register.csv) | Editable register header |
| [templates/gap-register.csv](templates/gap-register.csv) | Gap assessment tracker |
| [templates/applicability-register.csv](templates/applicability-register.csv) | Control applicability working register |
| [templates/corrective-action-register.csv](templates/corrective-action-register.csv) | Corrective action and closure tracker |
| [templates/internal-review.md](templates/internal-review.md) | Internal review plan and report outline |

## Reference and license

The official [ISO/IEC 27001:2022 standard](https://www.iso.org/standard/27001) concerns establishing and improving an information security management system. Obtain the authorized current standard and applicable amendments for actual conformity assessment. The templates here use original wording; no ISO requirement or Annex A control catalogue is reproduced. This project is neither affiliated with nor endorsed by ISO or the training provider.

Original toolkit materials are distributed under the [MIT License](LICENSE). Third-party materials are not included.
