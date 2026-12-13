# Robotics Engineer — Execution System

This directory holds actual executable implementations for the robot interfaces, sensors/actuators, control loops, kinematics, motion planning, simulation and safety constraints domain. Documentation alone is not an execution capability.

## Expected implementation types
- robot adapters
- sensor/actuator drivers
- simulation scenarios
- control/planning modules

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.