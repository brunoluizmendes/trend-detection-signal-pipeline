select
        cast(search_signal_id as varchar) as search_signal_id,
cast(topic_name as varchar) as topic_name,
cast(date as date) as date,
cast(search_volume as double) as search_volume,
cast(growth_score as double) as growth_score
    from {{ ref('search_signals') }}
