PROTECTED_ACTIONS={"destructive_or_irreversible","production_change","system_wide_install","credential_access","external_side_effect","outside_workspace","security_or_privacy_boundary_change"}
def requires_approval(category):return category in PROTECTED_ACTIONS
