# Installed Shared Tools

Intelligent Brain installs each managed Python package into its own `Installed/<tool-id>/` directory. Do not manually add Engineer-specific copies here. The authoritative inventory is `../Registry.json`; each installed tool has an `intelligent-tool.json` manifest. This directory starts empty apart from this guide and is populated only when a real task requests a missing tool.
