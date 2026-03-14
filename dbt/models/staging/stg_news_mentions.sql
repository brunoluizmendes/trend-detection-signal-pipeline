select
        cast(signal_id as varchar) as signal_id,
cast(topic_name as varchar) as topic_name,
cast(published_at as timestamp) as published_at,
cast(mention_count as bigint) as mention_count,
cast(sentiment_score as double) as sentiment_score
    from {{ ref('news_mentions') }}
