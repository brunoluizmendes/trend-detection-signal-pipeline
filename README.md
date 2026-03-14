# Trend Detection Signal Pipeline

        Python-based trend detection pipeline for news, social, and search signals with normalized scoring, alert readiness, and auditable event logging.

        This repository is built as a public consulting portfolio for Upwork and mirrors how a senior data engineer would package a production-facing SMB data ops engagement: small surface area, strong operating model, explicit data contracts, and observability that makes failures auditable.

        ## Outcome

        Packages generic trend detection work as a repeatable pipeline: ingest multi-source signals, standardize them, score rising topics, and publish alert-ready records for downstream ops or growth workflows.

        ## Buyer Focus

        Growth, content, or market-intelligence teams that want trend monitoring without hand-curated spreadsheets or fragile scripts.

        ## Architecture Snapshot

        - Keeps source-specific ingestion separate from normalized scoring so signal rules can evolve safely.
- Uses explicit operational artifacts to support replay, backfill, and threshold tuning.
- Models trending topics as a data product that can feed BI, CRM, or notification systems.

        ## Tech Stack

        - `Python 3.11`
- `Multi-source signal normalization`
- `dbt + DuckDB analytics layer`
- `Structured event logging`
- `Trend scoring and alert publishing`
- `Terraform for GCP scheduler and datasets`
- `GitHub Actions CI`

        ## Core Entities

        - `news_mentions`
- `social_signals`
- `search_signals`

        ## Operational Controls

        - Duplicate topic signal IDs are rejected before scoring runs.
- News, social, and search signals are cast into consistent contracts for dbt models.
- Publish uses deterministic keys to support downstream alert replay without duplicates.

        ## Local Demo

        ```bash
        python -m venv .venv
        source .venv/bin/activate
        python -m pip install --upgrade pip
        python -m pip install -e '.[dev]'
        python -m trend_detection_pipeline demo
        ```

        The demo performs:

        1. synthetic ingestion into raw operational artifacts
        2. validation and reconciliation into `dbt/runtime_seeds`
        3. `dbt seed`, `dbt run`, and `dbt test` against local DuckDB
        4. publish/outbox generation with run and event logs

        ## Repository Layout

        - `src/trend_detection_pipeline`: pipeline code, config loading, logging, domain definitions
        - `dbt/`: runnable dbt project using local DuckDB for the demo workflow
        - `infra/terraform/`: minimal deployable baseline for `GCP`
        - `docs/`: architecture notes and operational runbooks
        - `tests/`: unit and smoke coverage for pipeline contracts

        ## Cloud Deployment Story

        The repo runs locally on DuckDB for fast demos, while the deployment story maps to GCP storage, BigQuery analytics, and scheduled hourly collection.

        ## Runbooks Included

        - Adjust keyword/topic sets or scoring thresholds without changing publish semantics.
- Replay an hourly or daily window after delayed source delivery.
- Use dead-letter records to isolate malformed source payloads quickly.
