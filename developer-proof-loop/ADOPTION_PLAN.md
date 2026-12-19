# Adoption Plan

## Launch announcement

CAIN-42 Developer Proof Loop is a free, local-first workflow that establishes a repository baseline, finds actionable code risks, prepares approval-gated fixes, and independently verifies the result without uploading source code.

## Technical article

Suggested title: **Why a Generated Patch Is Not Proof**. Demonstrate baseline capture, a deterministic finding, an approved patch, a deliberately bad remediation, and the resulting non-VERIFIED verdict.

## Starter issues

1. Add a bounded JavaScript finding with fixtures.
2. Add a clean-environment installation test.
3. Add a standalone receipt verifier that recomputes the receipt hash.

## Feedback

Users should report target language, command, receipt, exact revision, expected behavior, and whether the repository is public. Remove secrets before sharing receipts.

## Roadmap

1. Harden receipt verification and release manifests.
2. Add one tested JavaScript check.
3. Add dependency evidence only through approved local tooling.
4. Publish only after owner/legal approval.
