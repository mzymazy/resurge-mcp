# Independent Replay Bundle

`evidence/replay-bundle.json` records SHA-256 hashes for the evidence and protocol artifacts needed for independent review.

A reviewer should obtain the repository, verify the bundle hashes, and run `./replay.sh`. A mismatch means the evidence package changed and must not be compared with the recorded report.
