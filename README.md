# Flag Persistence Research

Research archive for degree-one total persistence in flag-complex filtrations, motivated by Conjecture 34 in Beers & Botnan, *Extremal Betti Numbers and Persistence in Flag Complexes* (SoCG 2025; DOI: 10.4230/LIPIcs.SoCG.2025.14).

**Research status.** The published balanced construction is beaten at 12 vertices over every field, with total persistence 520 versus 519. Whether the best complete bipartite split gives the unrestricted asymptotic optimum remains open. [All-fields comparison](workstreams/junqi/TRANSFER.md) · [Finite certificate](workstreams/junqi/UNRESTRICTED_N12.md)

Junqi's local rigidity argument is under review in [PR #9](https://github.com/qsc032376-hash/flag-persistence-research/pull/9). It bounds the normalized lifetime of designated originals by $B_*-0.1598167563D_*^2$ for target-size edit $D_*\le10^{-1000000}$. For actual Betti filtrations the relevant limit is that of all edges free at insertion. Establishing that every near-maximizer enters this neighborhood is an open stability problem. [Betti bridge](workstreams/junqi/BETTI_BRIDGE.md) · [Review checklist](workstreams/junqi/effective-local-radius/REVIEW.md)

The local rigidity and transfer proofs have no full Lean kernel verification. The recorded Lean 4.24.0 run covers twelve scalar lemmas in the attachment argument. Rational certificates and finite replays have separate scopes. [Kernel log](workstreams/junqi/low-degree-attachment-rigidity/lean_replay.log) · [Numerical checks](workstreams/junqi/effective-local-radius/RESULTS.md)

## Contents

- `phases/`: 54 available original numerical/research phase directories (some directories span multiple phases).
- `lean/` contains historical project snapshots and research notes through LXVI.
- `archives/`: 69 original ZIP packages, kept unchanged.
- `SHA256SUMS.txt`: checksums for 1056 copied original files.
- `publish-private.sh`: optional GitHub CLI helper for first publication as a private repository.

The archive contains all matching research directories and ZIPs available in the working environment at packaging time. Expanded snapshots exclude Python bytecode caches and local build caches; original ZIPs are untouched. Historical results may contain superseded statements, errors, or incomplete proofs. Missing historical directories have not been reconstructed from conversation summaries.

## Start here

- [LXIV concentration and exceptional vertices](lean/FlagPersistenceLean-LXIV/README-LXIV.md)
- [LXV–LXVI chronological capacity and reported parameter boxes](lean/FlagPersistenceLean-LXV-LXVI/README.md)
- [Local rigidity and reproducible checks](workstreams/junqi/effective-local-radius/RESULTS.md)
- [Historical Lean XVII project](lean/FlagPersistenceLean-XVII/)
- [Earlier XCIV phase](phases/persistence_phase93/)

To try the historical XVII snapshot, install Elan/Lean and run the following commands from the repository root.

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
