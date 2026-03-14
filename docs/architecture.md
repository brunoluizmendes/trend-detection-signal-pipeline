# Architecture

        ## Objective

        Python-based trend detection pipeline for news, social, and search signals with normalized scoring, alert readiness, and auditable event logging.

        ## Design Notes

        - Keeps source-specific ingestion separate from normalized scoring so signal rules can evolve safely.
- Uses explicit operational artifacts to support replay, backfill, and threshold tuning.
- Models trending topics as a data product that can feed BI, CRM, or notification systems.

        ## Local Data Flow

        1. Python ingestion writes raw JSONL artifacts to `artifacts/raw/`.
        2. Validation and reconciliation write clean CSVs to `dbt/runtime_seeds/`.
        3. dbt builds staging and analytics models on local DuckDB.
        4. Publish writes an auditable outbox plus published payloads.
        5. All steps emit `pipeline_runs`, `pipeline_events`, and `dead_letter` artifacts.

        ## Why This Matters

        The repository is intentionally small enough to review quickly while still exposing the operating model clients usually care about: reliable retries, clean reconciliation points, and a clear handover path to managed cloud services.
