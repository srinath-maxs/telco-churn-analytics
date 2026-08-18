with staged as (
    select * from {{ ref('stg_telco_churn') }}
)
select
    *,
    case
        when tenure <= 6  then '0-6'
        when tenure <= 12 then '7-12'
        when tenure <= 24 then '13-24'
        when tenure <= 48 then '25-48'
        else '49-72'
    end as tenure_bucket,
    case when internet_service = 'No' then 0 else 1 end as has_internet,
    case when contract = 'Month-to-month' then 1 else 0 end as is_month_to_month,
    (
        (case when online_security   = 'Yes' then 1 else 0 end) +
        (case when online_backup     = 'Yes' then 1 else 0 end) +
        (case when device_protection = 'Yes' then 1 else 0 end) +
        (case when tech_support      = 'Yes' then 1 else 0 end) +
        (case when streaming_tv      = 'Yes' then 1 else 0 end) +
        (case when streaming_movies  = 'Yes' then 1 else 0 end)
    ) as num_addon_services,
    round(total_charges / nullif(tenure, 0), 2) as avg_charge_per_month
from staged
