# BriefCourt — Freelance Delivery Disputes, Judged On-Chain

BriefCourt is an Intelligent Contract on **GenLayer** that settles freelance
delivery disputes without a human arbitrator. A client opens a case with a
brief, acceptance criteria, and the freelancer's deliverable; GenLayer
validators independently ask an LLM whether the deliverable meets the
criteria and reach consensus on the verdict through the prompt-comparative
equivalence principle. The verdict — PASS or FAIL — is stored on-chain and,
in a full deployment, releases or refunds the escrow.

Cases are framed as **Internet Court** cases: a work agreement, evidence
(the deliverable), and a judgment — with GenLayer supplying the court.

## Live deployment (GenLayer Studionet)

| | |
|---|---|
| Contract | `0xC625bAa907fDf2126CE6e6771C9bdF886e269939` |
| Deploy tx | `0x6c8a38d22719bb88b0ab65db209ff321baf1ab6fc5a0c2bc196b2e1aa1c1ce58` (finalized) |
| First case tx | `0xf4855c3327f9960450f383c595a3e1ac662d67a9bbd64de6e4c933056c93d36c` (finalized) |
| First verdict | **PASS** — deliverable met the stated criteria |

## Files

- `brief_court.py` — the Intelligent Contract (py-genlayer v0.4.0 runner).
  Storage is a single JSON ledger of cases; public methods take string
  arguments so anyone can call them from GenLayer Studio.
- `index.html` — a one-page interface presenting the live case, the verdict,
  and reproduction steps.

## Contract API

- `open_case(brief, criteria, deliverable)` — judges the deliverable against
  the criteria via validator consensus and stores the case with its verdict.
- `get_case(case_id)` — returns the stored case (JSON), including `verdict`.
- `case_count()` — returns how many cases have been judged.

## Reproduce

1. Open [GenLayer Studio](https://studio.genlayer.com) and fund the built-in
   account from the Studio faucet (Studionet GEN is free).
2. Create a file with the source of `brief_court.py` and deploy it from
   Run and Debug (the constructor takes no arguments).
3. Call `open_case` with your own brief, criteria, and deliverable; wait for
   consensus (about a minute).
4. Read the result with `get_case("0")` and `case_count()`.

## Why GenLayer is the product

The judgment itself is subjective — no deterministic code can decide whether
a piece of writing satisfies a brief. BriefCourt only works because GenLayer
validators run the same LLM judgment independently and agree on the outcome
on-chain. Remove GenLayer and the court disappears.
