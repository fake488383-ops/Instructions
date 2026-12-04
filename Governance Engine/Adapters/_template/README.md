# Reusable External-Service Adapter Template

Use this scaffold when the user asks the framework to integrate with or follow an external engineering/service platform such as Azure DevOps, Jira, GitLab, or another supported service.

## Instantiation
1. Copy this folder to `Governance Engine/Adapters/<service-id>/`.
2. Replace the template manifest with the service's real identity, API version, supported capabilities, and authentication method.
3. Implement only operations supported by the service's official API and the active host's granted permissions.
4. Keep credentials in the host secret store or environment variables; never put tokens in source, manifests, logs, or reports.
5. Add service-specific request/response mapping, pagination, rate-limit handling, retries, and error classification.
6. Run harmless read-only connection and capability checks first. Perform writes only when they are within the user's explicitly requested task scope.
7. Record actual API responses/status and verify each write by reading the changed resource back.

## Important
This is a reusable scaffold, not a working connection to any service. Renaming the folder or changing the provider name is not enough: each service has different APIs, authentication, resource models, permissions, and supported operations. Do not claim CONNECTED until a real authenticated request succeeds. Do not claim a write succeeded until it is independently read back and verified.

Keep external-service adapters separate from AI Agent runtime adapters. The latter implement `Governance Engine/Agent/adapter_protocol.py` and dispatch real Engineer sessions; a service adapter talks to a platform API and does not itself prove multi-agent dispatch.
