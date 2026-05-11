# Security Policy

## Supported versions

This is a personal open-study project. Only the latest deployed version on
`gccg-sb.vercel.app` (and the current `main` branch) is supported.

## Reporting a vulnerability

If you discover a security vulnerability in:

- The viewer (Astro / Svelte client code under `viewer/`)
- The build pipeline (Python scripts under `scripts/`)
- The deployment configuration (`vercel.json`, `.github/workflows/`)

please **email** the maintainer instead of opening a public GitHub issue:

> **narnia0981@gmail.com** — Hyunbin Jang (Rhizome)

Subject prefix recommended: `[security] <one-line summary>`.

Please include:

- Description of the vulnerability and impact
- Steps to reproduce (proof-of-concept if available)
- Affected component(s)
- Suggested mitigation, if known

We aim to acknowledge reports within **7 days** and to remediate or publicly
disclose critical issues within **30 days**.

## What is out of scope

Use a regular GitHub Issue (not this channel) for:

- Content errors, typos, or factual mistakes in study materials
- LLM-generated content accuracy concerns
- Third-party dependency CVEs already tracked by Dependabot
- Feature requests / UX feedback

## Hall of fame

If you would like to be credited for a disclosure, mention so in your report
and we will list you in release notes after remediation.
