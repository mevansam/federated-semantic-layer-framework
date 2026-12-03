# Contributing

Contributions to this distribution are welcome: the specifications in `docs/`, the bootstrap-build template, and the domain packs.

## License of contributions

The distribution is licensed under the [Apache License, Version 2.0](./LICENSE). You agree that your contribution is licensed under the same license (Apache License, Section 5).

## Developer Certificate of Origin

Each commit SHALL have a sign-off line. The sign-off states that you agree to the [Developer Certificate of Origin](https://developercertificate.org/) (DCO), version 1.1: you wrote the change, or you have the right to submit it under the license of this project.

Add the sign-off with `git commit -s`. Git adds this line to the commit message:

```text
Signed-off-by: Your Name <your.email@example.com>
```

Use your real name and an email address that you use. CI checks each commit of a pull request and rejects a commit without a sign-off (Governance and Tooling Design Specification, REQ-LIC-5).

## How to change the specifications

Follow the maintenance rules in [docs/README.md](./docs/README.md), Section 7:

- Write in ASD-STE100 Simplified Technical English.
- Record decisions in the decision register (`docs/decisions.md`) only.
- Keep industry content in a domain pack. The framework specifications stay domain-neutral.
- Put each working version in a new timestamped folder, `docs/tmp/MMDDYYYY-HHMM/`. Copy the approved version in place to `docs/`.
