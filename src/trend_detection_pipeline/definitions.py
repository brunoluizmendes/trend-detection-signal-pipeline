from __future__ import annotations

SEED_DATA = {
    "news_mentions": [
        {
            "mention_count": 24,
            "published_at": "2026-03-01T07:00:00",
            "sentiment_score": 0.72,
            "signal_id": "NEWS-1001",
            "topic_name": "open-banking"
        },
        {
            "mention_count": 19,
            "published_at": "2026-03-01T07:30:00",
            "sentiment_score": 0.55,
            "signal_id": "NEWS-1002",
            "topic_name": "retail-media"
        },
        {
            "mention_count": 19,
            "published_at": "2026-03-01T07:30:00",
            "sentiment_score": 0.55,
            "signal_id": "NEWS-1002",
            "topic_name": "retail-media"
        }
    ],
    "search_signals": [
        {
            "date": "2026-03-01",
            "growth_score": 1.42,
            "search_signal_id": "SEA-3001",
            "search_volume": 125,
            "topic_name": "open-banking"
        },
        {
            "date": "2026-03-01",
            "growth_score": 1.16,
            "search_signal_id": "SEA-3002",
            "search_volume": 88,
            "topic_name": "retail-media"
        }
    ],
    "social_signals": [
        {
            "captured_at": "2026-03-01T07:10:00",
            "engagement_count": 410,
            "mention_count": 67,
            "momentum_score": 1.34,
            "social_signal_id": "SOC-2001",
            "topic_name": "open-banking"
        },
        {
            "captured_at": "2026-03-01T07:45:00",
            "engagement_count": 325,
            "mention_count": 54,
            "momentum_score": 1.08,
            "social_signal_id": "SOC-2002",
            "topic_name": "retail-media"
        }
    ]
}

ENTITY_RULES = {
    "news_mentions": {
        "date_field": "published_at",
        "numeric_fields": [
            "mention_count",
            "sentiment_score"
        ],
        "required_fields": [
            "signal_id",
            "topic_name",
            "published_at",
            "mention_count"
        ],
        "unique_field": "signal_id"
    },
    "search_signals": {
        "date_field": "date",
        "numeric_fields": [
            "search_volume",
            "growth_score"
        ],
        "required_fields": [
            "search_signal_id",
            "topic_name",
            "date",
            "search_volume"
        ],
        "unique_field": "search_signal_id"
    },
    "social_signals": {
        "date_field": "captured_at",
        "numeric_fields": [
            "engagement_count",
            "mention_count",
            "momentum_score"
        ],
        "required_fields": [
            "social_signal_id",
            "topic_name",
            "captured_at",
            "mention_count"
        ],
        "unique_field": "social_signal_id"
    }
}

RELATION_CHECKS = [
    {
        "key": "topic_name",
        "left_entity": "social_signals",
        "left_metric": "mention_count",
        "mode": "less_or_equal",
        "right_entity": "search_signals",
        "right_metric": "search_volume",
        "tolerance": 1.0
    }
]

PRIMARY_ENTITY = "news_mentions"
PUBLISH_TARGET = "bigquery.trend_alerts"
