# qnx-brief

A host-based developer tool for **QNX 8.0 (QNX Everywhere)** projects, built for the
QNX Global Hackathon (Developer Tooling & Host Tools category).

QNX SDP builds (`qcc` / `ntoaarch64-gcc` / `ntox86_64-gcc`, recursive `make` over
`common.mk` trees) can bury the one error that matters under thousands of log lines.
qnx-brief reads a build log and produces a one-page brief:

- error / warning counts and overall status (`CLEAN` / `OK_WITH_WARNINGS` / `FAILED`)
- targets that were linked (`-o` outputs of the QNX toolchain drivers)
- the hottest files (most errors first)
- the single next action: the first error, with file and line

## QNX connection

This is a host tool (Windows / macOS / Linux, Python 3 standard library only) that
analyzes software targeting QNX 8.0: it recognizes QNX SDP toolchain invocations
(`qcc -Vgcc_ntoaarch64le`, `ntoaarch64-gcc`, `ntox86_64-gcc`), QNX header/source
diagnostics, and linker failures from QNX targets. It does not require a QNX
target or QEMU to run; it supports the build/debug loop on the host.

- QNX version targeted: **QNX 8.0 (QNX Everywhere / SDP 8.0)**
- Target: host tool for QNX 8.0 software (aarch64le / x86_64 toolchains)
- Toolchain analyzed: QNX SDP `qcc` and GNU cross drivers (`ntoaarch64-gcc`, `ntox86_64-gcc`)

## Run

```sh
python3 qnx_brief.py sample-build.log
python3 qnx_brief.py --json sample-build.log
cat build.log | python3 qnx_brief.py
python3 test_qnx_brief.py
```

Exit code is `1` when the log contains errors, `0` otherwise, so it can gate CI.

## Example

Input: `sample-build.log` (a synthetic QNX SDP build log, labeled as such).
Output:

```
# QNX build brief — FAILED
Errors: 3  Warnings: 1  Targets: build/life_brief
Hottest files: main.c (1), sensor.c (1), (linker) (1)
Next action: fix main.c:42 — 'sched_setscheduler' undeclared (first use in this function)
```

## License

MIT — see `LICENSE`.
