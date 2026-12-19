# Falsework Guide

Falsework currently checks Python for dynamic execution (`eval`, `exec`), shell invocation risks, swallowed bare exceptions, parse errors, and credential/private-key-like patterns. Findings are deterministic and include a stable ID derived from category, location, and evidence.

The scanner is intentionally conservative. A finding is a review lead, not proof of exploitability. Unsupported languages and skipped test files are disclosed rather than silently treated as clean.
