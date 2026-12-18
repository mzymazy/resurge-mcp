# Hosted CI Equivalent

`release/hosted-ci-equivalent.sh` runs the same compile, conformance, E2E, and release-gate steps used by the hosted workflow. It provides a local baseline when hosted CI evidence is unavailable.

Local equivalence is not a substitute for hosted CI evidence. The release gate records this distinction.
