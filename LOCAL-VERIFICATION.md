# Local verification

Run checks on local hardware. Do not enable GitHub Actions, hosted jobs, artifact uploads or paid storage without explicit approval. Keep scripts, compact results, certificates and reproduction steps in version control. Earlier instructions referring to hosted checks are historical.

## Getting started

Use a disposable local checkout with the project dependencies installed. Run these initial checks from the repository root. Review resource requirements before starting longer computations.

```sh
set -e
make test
make verify
make check
```

## Reproducing additional checks

The archived recipes below record exact dependency versions where pinned, test selections and build options. Use the relevant local commands with the indicated working directories. Omit runner setup, credentials, publication, repository writes and artifact uploads. Keep outputs locally and compare them with the checked-in references.

- [latex.yml](https://github.com/long-mathematics/nonuniform-random-permutations/blob/8574c25dc9eef525d698c5aeb029764166edd3ae/.github/workflows/latex.yml)
