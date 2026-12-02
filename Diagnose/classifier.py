"""Normalize check failures for domain routing."""
CATEGORIES = {"PRODUCT_DEFECT", "TEST_DEFECT", "ENVIRONMENT_FAILURE", "TOOLCHAIN_FAILURE",
              "PROVIDER_FAILURE", "PERMISSION_BLOCK", "TIMEOUT", "UNKNOWN"}
def classify_failure(*, timeout=False, permission=False, provider=False, infrastructure=False,
                     test_harness=False, reproducible_product_failure=False) -> str:
    if timeout: return "TIMEOUT"
    if permission: return "PERMISSION_BLOCK"
    if provider: return "PROVIDER_FAILURE"
    if infrastructure: return "ENVIRONMENT_FAILURE"
    if test_harness: return "TEST_DEFECT"
    if reproducible_product_failure: return "PRODUCT_DEFECT"
    return "UNKNOWN"
