select
        cast(social_signal_id as varchar) as social_signal_id,
cast(topic_name as varchar) as topic_name,
cast(captured_at as timestamp) as captured_at,
cast(engagement_count as bigint) as engagement_count,
cast(mention_count as bigint) as mention_count,
cast(momentum_score as double) as momentum_score
    from {{ ref('social_signals') }}
