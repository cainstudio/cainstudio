# CAIN-42 / cainstudio — Third-party code review

Date: 2026-12-18. **Status: NOT PERFORMED.** This document records the state of the
review and what remains; it is not a completed review.

## 1. What would be required

A third-party code review requires, per repository:

- listing every non-original file (vendored libraries, copied snippets, generated
  artifacts, datasets);
- identifying each third-party component's license and its compatibility with the
  intended outgoing license (MIT / CC-BY-4.0 / Apache-2.0);
- checking `NOTICE`/attribution obligations;
- checking that generated artifacts (JSON/SVG/HTML reports) do not embed third-party
  material without attribution.

## 2. What was actually done

- Name/metadata inventory only (956 repos).
- Spot-checked file *trees* of ~8 highest-risk repos via the API. No per-file content
  diffing of source against third-party code.

## 3. Conclusion

Cannot certify any repository as free of third-party licensing concerns. Until this
review is run (or scoped to the repos actually being licensed), license *application*
must be treated as pending owner approval. The 17 NOASSERTION repos already assert a
dual license; the 58 no-license repos must not receive an automatic license without at
least a sampled third-party check.
