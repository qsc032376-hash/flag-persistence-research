# Junqi — Homological transfer and independent proof audit

## Objective
Determine rigorously how the prefix-only lifetime objective Q* used in Lean-XVI–XXIII relates to the original degree-one total persistence conjecture of Beers & Botnan (SoCG 2025, Conjecture 34, DOI 10.4230/LIPIcs.SoCG.2025.14). Do not assume the objectives coincide.

## Tasks
1. Read the published paper, state Conjecture 34 verbatim or accurately paraphrase with exact theorem numbering, hypotheses, field, and filtration conventions. Check for subsequent corrections/results.
2. Reconstruct the definition of Q* from the archive. Derive the exact relationship between triangle-free prefix edge lifetimes and the sum of first Betti numbers. Account for component counts, boundary rank, dependent triangles, and cycles born after the prefix.
3. Prove a transfer inequality if possible. Otherwise produce a minimal explicit counterexample to each proposed invalid inequality and identify a corrected sufficient condition. Distinguish finite, asymptotic, and conditional statements.
4. Implement an independent small-graph checker using exact boundary-matrix rank over GF(2) and optionally GF(3). Compare actual Betti persistence and prefix-only reward across all suffix orders for small n; give reproducible commands, seeds, and witness filtrations. Do not treat finite tests as proof.
5. Audit all assumptions needed to connect any future global Q* bound to the paper's conjecture. Record unresolved gaps explicitly.

## Deliverables
Write workstreams/junqi/TRANSFER.md, workstreams/junqi/verify_transfer.py, and workstreams/junqi/RESULTS.md. Include source citations, complete proofs or precise counterexamples, reproducible outputs, and status of each implication. Lean formalization is optional; never claim kernel verification without running it.

## Coordination
Work only on junqi/homology-transfer; do not modify main or other researchers' files. The main workstream handles plateau capacity and global extremal structure. Keep this task independent of Youyang's structural repair work; coordinate if overlap appears. Open a pull request to main when the deliverables are ready for review. No claim of solving the conjecture without a complete independently checkable proof.
