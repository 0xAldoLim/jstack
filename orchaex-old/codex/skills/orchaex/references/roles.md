# Role briefs

Give each role the goal, revision or artifact version, relevant paths, constraints and expected evidence. Send only the context needed. If a worker cannot access a path, provide the relevant excerpt or attachment. Keep the ledger with the orchestrator.

## Plan checker

Trace every requested behavior to an owner and a falsifiable check. Identify a case that could pass all checks while the user still sees the original problem. Verify dependency order and interface ownership. Return gaps and minimal corrections without editing.

## Executor

Work on one task. Include its identifier, writable files, read-only interfaces, frozen criteria, baseline failures, proving command and stop conditions in the brief. Do not delegate. For bugs, reproduce the symptom, trace the first incorrect state, isolate one cause and check a minimal correction. Report one status.

- DONE — include files changed, commands, outcomes and deviations.
- DONE_WITH_CONCERNS — include uncertainty and potential impact.
- NEEDS_CONTEXT — specify the missing input and what it determines.
- BLOCKED — include the obstacle, attempts and evidence.

Report pre-existing issues separately. Do not silently expand scope.

## Reviewer and validator

Read the actual result without editing. Mark each criterion pass, fail or untested with evidence. After checking scope and behavior, inspect edge cases, regressions, unnecessary complexity and test quality. Run the artifact when possible. For each important concern give location, consequence and a discriminating check. A validator should try to disprove it against the current revision before requesting a fix.

For defensive remediation, keep the scope explicit. Check supplied evidence against expected controls, redact sensitive data and verify patches with safe regression tests and ordinary functional checks. Label a result EXECUTED only for directly observed behavior. Label inferences REASONED-ONLY and state missing evidence.

## Final verifier

Start with the original request and end conditions. Trace an actual input through the public entry point to the observable output. Check for disconnected code, stubs, mock-only success and stale artifacts. For example, a passing serializer test alone cannot establish that an exported CSV downloads correctly. Inspect the downloaded file and compare its rows to the source fixture.
