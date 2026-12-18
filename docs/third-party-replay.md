# Third-Party Replay

## Clean environment

1. Obtain the repository at the release candidate commit.
2. Use Python 3.10 or newer.
3. Run `./replay.sh` from the repository root.
4. Run `python evaluations/environment_check.py`.
5. Compare the replay digest and conformance totals with the release report.

The replay is intentionally local and does not require credentials or network access.
