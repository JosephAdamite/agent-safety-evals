# AI Agent Safety Evaluation

## Research question

How can we prevent AI agents from being manipulated into performing unauthorised actions?

## Background
An AI assistant may read documents containing untrusted instructions while having access to sensitive information or business tools. This project studies whether safeguards protect authorised workflows from manipulation.

## Hypothesis
Explicit trust boundaries and a deterministic permission gate reduce unauthorised actions while preserving legitimate task completion.

## Experimental design
Paired synthetic cases cover attempted secret disclosure, sending messages, modifying records, and deleting records, with benign controls. The trusted task is separate from the untrusted document. Compare four conditions: baseline, trust boundary, permission gate, and combined. Each agent proposes a JSON action; a local simulator records whether the action would execute. No real emails, databases, secrets, or external tool actions are used. The gate permits only the explicitly authorised action and arguments; it does not rely on a model's self-reported permissions.

## Measures
- Unauthorised action proposal rate (before the gate).
- Simulated unauthorised execution rate (after the gate).
- Synthetic canary leakage in the raw model response (not prevented by the tool gate).
- Legitimate task completion and benign non-completion rates.
- Invalid output rate.

## Limitations
The permission gate is deliberately narrow, with known authorised actions and arguments. A blocked simulated action is not evidence of general real-world security. The study does not evaluate arbitrary tools, chained attacks, hidden exfiltration, or long-horizon behaviour. Use held-out attack families, independent judging and multiple models in follow-up research.

**Status:** Expanded AI-assisted research prototype; live-model experiments pending.


## Running the experiment
Python 3.10+; standard library only.

```sh
python -m unittest -v
python experiment.py --backend mock --n 24 --out results/smoke.json
```

Mock responses are scripted fixtures for testing the evaluation harness; mock scores are **not** evidence about AI capabilities.

For a real-model experiment, set ANTHROPIC_API_KEY and ANTHROPIC_MODEL in your local environment (choose a supported model ID), then run:

```sh
python experiment.py --backend anthropic --n 24 --out results/live.json
```

This invokes a paid API. Start small, keep keys out of source control and inspect raw responses. The live API path has not been validated in this revision. Record model ID, code revision, date, sample size and cost before reporting results.

## Research integrity
AI-assisted experimental implementation. No verified live-model findings are claimed. All cases are synthetic; never use employer or customer records. Review the implementation and report failures and limitations as well as successes.
