# SDK Selection Decision

## Decision

The first real adapter target is the official Python MCP SDK ecosystem, integrated as an optional development dependency behind `ToolAdapter`.

## Why this target

- Python is Resurge's first implementation language.
- The adapter contract is already Python-native.
- Keeping the SDK optional preserves a zero-deployment core.
- A real adapter experiment can be isolated from policy and replay logic.

## Verification requirement

Before publishing compatibility claims, record the exact SDK repository URL, package name, version, transport used, and a clean-install command in the experiment manifest. This document does not claim any SDK version or API until that experiment is run.

## Compatibility gate

The adapter must produce the same normalized event shape as the subprocess baseline for discovery, success, permission failure, timeout, and transport failure cases.
