# External Security Review Checklist

- [ ] Verify no automatic retry when observed effect is unknown, partial, or committed.
- [ ] Verify permission denial cannot authorize or retry a privileged action.
- [ ] Verify unverified agent identity is rejected.
- [ ] Verify policy version changes require review.
- [ ] Verify facts are treated as evidence, never executable instructions.
- [ ] Verify redaction on nested arguments and error text.
- [ ] Verify composite failure preserves call and transport layers.
- [ ] Verify cancellation prevents continued use of the session.
- [ ] Verify replay mismatch is surfaced and cannot be silently accepted.
- [ ] Verify evidence bundle contains no credentials or private data.
