# Runbook

        ## Day-2 Operations

        - Adjust keyword/topic sets or scoring thresholds without changing publish semantics.
- Replay an hourly or daily window after delayed source delivery.
- Use dead-letter records to isolate malformed source payloads quickly.

        ## Standard Recovery Flow

        1. Inspect `artifacts/ops/pipeline_runs.jsonl` and `pipeline_events.jsonl`.
        2. Confirm whether failures are ingest, validation, dbt, or publish related.
        3. Review `dead_letter.jsonl` for the rejected records and root-cause tags.
        4. Re-run the affected command or a bounded `backfill` after applying the fix.
        5. Validate downstream row counts and publish targets before closing the incident.
