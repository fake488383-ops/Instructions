# Monitoring

Provides continuous observation while a task is active.

Monitor only signals exposed by the configured runtime/environment:
- agent/Engineer session states and progress timestamps;
- task deadlines and inactivity thresholds;
- execution queue and active check health;
- repeated failures and retry exhaustion;
- Testing Engine component health.

Use event-driven updates or bounded polling. Monitoring must be stoppable, resource-bounded and transparent. If the provider exposes no heartbeat, report heartbeat as unavailable rather than inventing one. The framework does not run as a background daemon until a host process explicitly starts it.
