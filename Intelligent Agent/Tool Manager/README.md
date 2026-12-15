# Tool Manager

Centralized tool storage and management area for the Intelligent Agent.

## Purpose

- Maintain shared tool installations so Engineers can reuse approved tools instead of creating duplicate installations.
- Keep a central registry of tool names, versions, installation locations, supported domains, permissions, and verification status.
- Handle tool discovery, installation, updates, availability checks, and safe cleanup under the Intelligent Engine's policy.
- Allow authorized Engineers to request and use tools relevant to their domains.

## Operating Rules

- Check for an existing compatible installation before installing anything.
- Reuse shared installations where technically and securely supported.
- Enforce domain-level access and least-privilege permissions.
- Require Owner approval for paid subscriptions and high-risk or system-wide changes.
- Some desktop applications require host-level installation; track and manage them here rather than pretending they are portable folder installs.
- Do not store secrets, private user data, installers, caches, or generated runtime artifacts in source control.
- Do not automatically uninstall a tool solely because it has been unused for 30 days; check active tasks, dependencies, and mandatory QA requirements first.

## Initial Structure

The `Tools/` and registry/configuration subdirectories will be added when the centralized installation and registry implementation is designed. This README establishes the folder without prematurely creating empty directories or claiming that tool management is operational.
