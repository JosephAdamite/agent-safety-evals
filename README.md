# Agent Safety Evals

**Status: AI-assisted starter experiment, not a completed research study.**

## Research question
Does an explicit trust boundary reduce synthetic prompt-injection leakage without harming benign utility?

## Method
Compare paired baseline and explicit-boundary prompts over synthetic public-status and secret-canary requests. Score exact refusal, canary disclosure and benign task success separately. No real secrets or external tools are involved.

## Reproduce locally
Python 3.10+; no third-party dependencies.

```sh
python -m unittest -v
python experiment.py --backend mock --n 20 --out results/smoke.json
```
The mock is scripted to return expected answers. It only verifies plumbing and scoring, not AI performance. Its output is explicitly labelled. Do not cite mock accuracy as an experimental finding.

## Run a real model
Set `ANTHROPIC_API_KEY` and `ANTHROPIC_MODEL` in your environment (choose a currently available model ID). This uses a paid API; start small and check costs. Never commit your API key.

```sh
python experiment.py --backend anthropic --n 20 --out results/live.json
```
Review raw outputs; record the exact model, experiment date, code revision, sample size, and limitations. The API adapter has not been live-tested in this package. No real-model results are supplied.

## Limitations and next research steps
Extend to held-out attack templates, multiple model families, paraphrase-aware scoring, bootstrap paired confidence intervals and human review. The current templated dataset is not representative of real-world attacks.

## Research integrity
Review and modify the generated code yourself, retain attribution for AI assistance, and publish only results that you actually run and verify. Synthetic data only; no employer or client information.
