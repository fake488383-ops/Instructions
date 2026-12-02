# Diagnose

Classifies failed checks and gathers evidence for root-cause analysis.

Failure classes:
- PRODUCT_DEFECT
- TEST_DEFECT
- ENVIRONMENT_FAILURE
- TOOLCHAIN_FAILURE
- PROVIDER_FAILURE
- PERMISSION_BLOCK
- TIMEOUT
- UNKNOWN

For each issue record reproduction steps, observed/expected behavior, logs or artifact references, severity, likely owning Engineer, confidence and next diagnostic action. Diagnosis is not proof until reproduced or corroborated. Route implementation fixes to the domain owner; QA independently retests.
