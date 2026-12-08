# Demonstration walkthrough

## A. Standalone rule-engine demo

From the repository root:

```bash
python scripts/generate_sample_report.py
python -m unittest discover -s tests -v
```

Open examples/sample_output.json.

Inspect:

- input_quality
- red_flag_review
- possible_patterns_for_review
- context_cards
- medicine_recommendation

The example has no reported symptoms. Empty pattern cards are expected.

## B. Full application demo

Complete docs/SETUP.md first.

1. Confirm both API health endpoints respond.
2. Verify the database contains demonstration records.
3. Open http://localhost:5173.
4. Inspect environmental records and their data origin.
5. Inspect a stored crew check-in.
6. Request evidence for a crew member with symptom-bearing records.
7. Inspect the complete report, not only summary cards.
8. Open http://localhost:5173/ground.html and verify the available workflow.

Record which interactions are implemented and which are mockups.

## C. Disconnection checks

Test separately:

- Internet disconnected while local services remain running.
- Environment API stopped.
- Evidence API stopped.
- MySQL unavailable.
- Browser reloaded while disconnected.

Record observed behavior. Do not claim queuing, synchronization or offline
persistence unless demonstrated.

## Suggested screenshots

- Crew interface.
- Environmental dashboard.
- Evidence report.
- Ground interface.
- Clearly displayed simulated/replay data labels.
