# Philip's agent research notebooks — reference

This directory contains four Jupyter notebooks from Philip's agent experiments (v1–v4). They are research material for T14a/T14b (evaluation suite, scoring protocol and measured Agent limits). They are not product code, product tests or RISE acceptance evidence.

## What the notebooks are

- A local coding agent loop run in a notebook against models served by Ollama, with tools for listing, reading, searching and editing files in a small synthetic Python "shop" project.
- 10 short tasks (K1–K10) and 10 longer tasks (L1–L10), each with an automatic check of the resulting files. v1 only had L1–L5; L6–L10 were added from v2.
- All tasks, files and data are synthetic. No RISE code, confidential data or credentials are used.
- Notebook text, comments and printed output are in Swedish.

## Versions

| File | Run on | Main content |
|---|---|---|
| `agent_tests_v1_with_results.ipynb` | Google Colab, T4 GPU | First agent suite (15 tasks), 3 repetitions, gpt-oss:20b and qwen2.5:7b, concurrency test |
| `agent_tests_v2_with_results.ipynb` | Google Colab, T4 GPU | Full 20-task suite, improved loop, gpt-oss:20b and qwen3:14b, failure traces |
| `agent_tests_v3_with_results.ipynb` | Kaggle, T4 GPU | Search tool, interventions against early "done", guards against destructive edits |
| `agent_tests_v4_with_results.ipynb` | Kaggle, T4 GPU | **Primary baseline.** Simulated backend (option B), new guards, project policy, strict vs standard system prompt, read-only mode |

Use v4 as the primary reference and v1–v3 as history. Section numbers referred to in the Master Plan (§11.1) are v4 sections unless stated otherwise: 2.4 tasks and checks, 5.2 statistics (Wilson/Newcombe intervals), 5.4–5.6 test 1 results and traces, 6 prompt test, 6B read-only test.

## SHA-256

| File | SHA-256 |
|---|---|
| `agent_tests_v1_with_results.ipynb` | `b0a20b127aba6285e120d9223ce6a5b7858af45def60d582dbf28059f45f6bcc` |
| `agent_tests_v2_with_results.ipynb` | `b54b88cb2ae6b755e866147685bdc53ca0a0b24b42207892a94739ac93894827` |
| `agent_tests_v3_with_results.ipynb` | `43c9e89fd8e35726a9f7436680306c8aa706adffe4eb02032e74546f126639e7` |
| `agent_tests_v4_with_results.ipynb` | `753261e56e1b49d736b162182c270755e4a44439d431c48a2aff76e38f780a1f` |

## Limits of this evidence

- Each version uses a different configuration, small task counts and mostly one run per task, so the results do not show which model is better or that one version improved on another.
- The original task checks are partly coarse (for example K4 accepts any answer containing "3"). T14a must harden them before any scored product evaluation, as described in Master Plan §11.1.2.
- The notebooks allow writes, new files, multi-file edits, automatic approval and a `run_tests` tool. None of that is authorized product behavior.
- The notebooks download packages and models from the internet inside Colab/Kaggle. That setup is historical synthetic research, not a deployment or data-sharing precedent (D-24).
- The notebooks have not been rerun as part of the team baseline.

## Licence and permission

Philip contributes these notebooks to the project under the repository's MIT licence.
