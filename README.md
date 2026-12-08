# Environment Anomaly ML + Explainable Rule Engine

A Python portfolio prototype that combines environmental anomaly research with an explainable rule-based check-in review workflow.

The repository contains two related components:

- **ML notebooks:** investigate unusual temperature, humidity and CO2 readings using environmental telemetry.
- **Rule engine:** reads a JSON check-in and produces structured evidence, input-quality findings and human-review workflow suggestions.

The standalone rule-engine command below does not train or run the anomaly model. Anomaly flags and scores, when provided, are inputs from an upstream process.

## Status and scope

Research and simulation prototype. The ruleset is `0.2-draft`, not clinically reviewed or validated for spaceflight. Its output is not a diagnosis, treatment recommendation or proof of environmental causation. Report statuses describe this software's workflow, not medical clearance.

## Knowledge Engineering features

- Explicit rules and stable identifiers for safety flags, pattern cards and context cards.
- Supporting evidence, conflicting evidence and selected missing fields in pattern explanations.
- Rule metadata including source identifiers and review status.
- Separate handling of observations, context and human decisions.
- Validation of required fields and contradictory symptom selections.

This implementation uses Python functions and dictionaries. It does not currently implement a knowledge graph, RDF/OWL ontology or general-purpose inference engine.

## Workflow

```text
JSON check-in + optional environmental anomaly results
    -> input-quality checks
    -> reported safety flags and vital-sign review
    -> symptom-pattern evidence and context cards
    -> structured JSON report for human review
```

## Repository layout

```text
README.md
src/
    healthcare_rule_engine.py
    environment_anomaly_training.ipynb
    explainable_health_rule_engine.ipynb
examples/
    sample_checkin.json
    sample_output.json
docs/
    ML_AND_RULE_ENGINE.md
    RULE_CATALOG.md
tests/
    test_rule_engine.py
```

## Run the standalone rule engine

Use Python 3.10 or newer. Python 3.11 was used to verify this package. The standalone script uses only the Python standard library; the ML notebooks have separate dependencies.

From the repository root:

```bash
python src/healthcare_rule_engine.py examples/sample_checkin.json
```

To save a UTF-8 JSON report portably, including on Windows PowerShell:

```bash
python -c "import json; from pathlib import Path; from src.healthcare_rule_engine import evaluate_checkin; data=json.loads(Path('examples/sample_checkin.json').read_text(encoding='utf-8')); Path('report.json').write_text(json.dumps(evaluate_checkin(data), indent=2, ensure_ascii=False), encoding='utf-8')"
```

The synthetic example is a check-in with no reported symptoms or safety flags. Expected fields include:

```json
{
  "workflow_status": "draft_evidence_ready_for_review",
  "possible_patterns_for_review": [],
  "context_cards": []
}
```

The complete example report is in `examples/sample_output.json`. Report IDs and creation timestamps change between runs. Its timestamps describe report generation; the input timestamp describes the synthetic observation.

## Input and output

The sample contains invented records, no personal or patient information.

- `daily_context`: wellbeing and activity observations.
- `symptoms`: selected symptoms and their details; `no_current_symptoms` must be exclusive.
- `safety`: six explicit boolean answers checked by the engine.
- `environment`: optional measurements and upstream anomaly information.
- `environment_linkage`: explicit evidence-linkage confirmations used by the environmental context rule.

Output includes `input_quality`, `red_flag_review`, `possible_patterns_for_review`, `context_cards` and `recommended_next_actions`. It also explicitly states that medication recommendations are not generated.

## Rule provenance

See [the rule catalog](docs/RULE_CATALOG.md) for the trigger, purpose and provenance of each emitted rule and the validation/workflow logic.

The code labels two headache pattern cards with `NICE_CG150_TABLE1`. This is the implementation's source identifier, not independent verification that the encoding fully or correctly implements that guidance. Other rules are project-authored workflow logic unless a specific external source is documented.

## Verification

```bash
python -m unittest discover -s tests -v
```

The supplied suite covers missing information, conflicting symptom selections, evidence differences, safety escalation and environmental linkage. Two `expectedFailure` cases expose current gaps: string-valued unknown safety answers and conflicting legacy/current headache representations. Expected failures are documented defects, not passing features. An unexpected success means the behavior may have been fixed and the test should be updated.

Tests verify software behavior using synthetic data. They do not establish clinical validity, anomaly detection accuracy or operational reliability.

## Current limitations

- Input checking is partial, not a complete JSON schema. Some malformed nested objects can raise exceptions.
- Safety answers should be actual JSON booleans. `"unknown"` is not currently recorded as an unknown safety field; an omitted or null field is.
- A legacy top-level `headache` object overrides the corresponding entry in `symptoms`; contradictory representations are not reconciled. Prefer the list-based example format.
- Missing associated-symptom details can become an empty list instead of an explicit unknown.
- Environmental linkage confirmations are accepted as provided; timestamps and location equality are not independently verified by that rule.
- Headache pattern cards are partial comparisons and can be emitted with weak or missing supporting evidence.
- Overall workflow status does not aggregate every vital-sign review result. Inspect the report sections individually.
- No end-to-end clinical evaluation or spaceflight validation has been established.

## Data attribution and project context

Environmental research references the [NASA OSDR Environmental Data App](https://visualization.osdr.nasa.gov/eda/). The JSON example supplied here is synthetic and is not a NASA record. This is an independent portfolio prototype, not an official NASA product.

See [the existing project notes](docs/ML_AND_RULE_ENGINE.md) for the ML experiments and illustrations.

## Next improvements

1. Add strict input schemas and consistently represent unknown values.
2. Resolve or reject conflicting legacy/current representations.
3. Independently verify environmental time/location linkage.
4. Expand rule provenance and obtain appropriate domain review before any real-world use.
5. Add reproducible anomaly-model evaluation separately from rule-engine tests.

## Contributor information

Maintainer: San Htoo Khant Paing ([Leo-noah](https://github.com/Leo-noah)).

Document personal and team contributions in a separate section once confirmed: distinguish original implementation, reused libraries, model training, integration and external assistance. This README does not infer authorship of individual components.
