# Agent Adapters — Tests

Provider-specific adapter unit tests live here. These tests validate adapter parsing and service behavior without making live provider calls. The shared framework bootstrap discovers this directory as an independent test suite.

Adapter implementation and configuration templates remain owned by `Agent Adapters/`; shared orchestration remains outside this subsystem.
