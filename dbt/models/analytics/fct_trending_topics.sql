with news as (
    select topic_name, sum(mention_count) as news_mentions, avg(sentiment_score) as sentiment_score
    from {{ ref('stg_news_mentions') }}
    group by 1
),
social as (
    select topic_name, sum(engagement_count) as engagement_count, avg(momentum_score) as momentum_score
    from {{ ref('stg_social_signals') }}
    group by 1
),
search as (
    select topic_name, sum(search_volume) as search_volume, avg(growth_score) as growth_score
    from {{ ref('stg_search_signals') }}
    group by 1
)
select
    news.topic_name as business_key,
    search.search_volume as metric_value,
    news.news_mentions,
    coalesce(social.engagement_count, 0) as engagement_count,
    coalesce(search.search_volume, 0) as search_volume,
    coalesce(social.momentum_score, 0) as momentum_score,
    coalesce(search.growth_score, 0) as growth_score,
    news.sentiment_score
from news
left join social using (topic_name)
left join search using (topic_name)
