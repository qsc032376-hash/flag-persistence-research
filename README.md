# Flag Persistence Research

Research archive for degree-one total persistence in flag-complex filtrations, motivated by Conjecture 34 in Beers & Botnan, *Extremal Betti Numbers and Persistence in Flag Complexes* (SoCG 2025; DOI: 10.4230/LIPIcs.SoCG.2025.14).

**Status: ongoing research, not a completed proof.** The archived results are research drafts, not independently audited theorems. Lean proof sources have not been kernel-verified in the recorded environment. The latest reported numerical bounds rely on earlier reductions, which remain subject to audit. No claim is made that the conjecture is solved.

## Research Atlas

[**Open the Flag Persistence Research Atlas**](https://flag-persistence-atlas.qian-917.chatgpt.site/) — explore the research tree, proof dependencies, collaborative research progress, and contribution leaderboard.

## Contents

- `phases/`: 54 available original numerical/research phase directories (some directories span multiple phases).
- `lean/`: 16 available Lean project snapshots through Lean-XVII.
- `archives/`: 69 original ZIP packages, kept unchanged.
- `SHA256SUMS.txt`: checksums for 1056 copied original files.
- `publish-private.sh`: optional GitHub CLI helper for first publication as a private repository.

The archive contains all matching research directories and ZIPs available in the working environment at packaging time. Expanded snapshots exclude Python bytecode caches and local build caches; original ZIPs are untouched. Historical results may contain superseded statements, errors, or incomplete proofs. Missing historical directories have not been reconstructed from conversation summaries.

## Start here

- [Junrui: size and field boundaries](workstreams/junrui/RESULTS.md) — field independence of the optimum through 11 vertices, explicit torsion witnesses, exact finite computations, and sharpened transfer errors. General size classification and the optimal error exponent remain open.
- [Latest research note](lean/FlagPersistenceLean-XVII/README-XVII.md)
- [Latest Lean project](lean/FlagPersistenceLean-XVII/)
- [Earlier XCIV phase](phases/persistence_phase93/)

To try the latest Lean snapshot, install Elan/Lean and run from the project directory (this is a reproduction attempt, not a claim of a successful build):

```sh
cd lean/FlagPersistenceLean-XVII
lake update
lake exe cache get
bash check.sh
```

Archived Python/C++ programs and compiled binaries should be reviewed before running. Historical workflow configurations are stored in snapshot subdirectories and are not automatically activated at the repository root.

## Verify integrity

```sh
python3 verify_archive.py
```

## First private publication

Install Git and GitHub CLI (`gh`), authenticate using `gh auth login`, then run `bash publish-private.sh` from the repository directory. The script creates a new private repository under the authenticated account and pushes the initial commit. It refuses to publish if the directory is already part of a Git repository or if the target repository already exists.

## Import status

This GitHub import is incomplete until all original archives and source files have been pushed and verified. The full local research bundle is the source of truth.
