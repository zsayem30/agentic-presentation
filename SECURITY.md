# Security Policy

Please report security issues privately to the project maintainer before public
disclosure.

Security-relevant areas include:

- unsafe HTML or SVG generation;
- untrusted external assets;
- accidental publication of private source material;
- optional agent integrations that over-broaden permissions.

The deterministic renderer rejects scripts and event handlers inside inline SVG
visuals. Treat generated HTML as publishable content only after validation and
review.
