# Data and model provenance

## Environmental research source

NASA Open Science Data Repository Environmental Data App:

https://visualization.osdr.nasa.gov/eda/

Record the exact dataset identifier, downloaded filename, access date,
units, time range and applicable usage terms for each experiment.

## Separate data origins

Label records as one of:

- Historical source data.
- Historical replay.
- Synthetic demonstration data.
- Live telemetry, only when an actual live source is connected.

The sample check-in in examples/ is fictional.

## Expected importer columns

The current environmental CSV importer requires:

- Controller_Time_GMT
- Temp_degC_ISS
- RH_percent_ISS
- CO2_ppm_ISS

Document any renaming, filtering, missing-value handling and unit conversion.

## Model artifact

Existing scripts expect:

training_outputs/environment_iforest_v01.joblib

Document:

- How the artifact is produced.
- Training, validation and test data.
- Feature order.
- Threshold selection.
- Python and package versions.
- Model version and artifact checksum.
- Evaluation results and known failures.

The scripts expect a bundle containing fields such as model, features and
threshold. Provide an export procedure that matches the implementation.

Only load trusted joblib artifacts: deserialization can execute code.

## Rule provenance

The rule engine is separate from the environmental model.

Some pattern cards contain the source identifier NICE_CG150_TABLE1.
That identifier alone does not establish guideline compliance or clinical
validation. Record the exact reference and mapping before making such claims.

## Evaluation scope

Rule-engine tests verify program behavior.

Anomaly-model evaluation must be reported separately and must distinguish
statistical anomalies from confirmed health or safety events.
