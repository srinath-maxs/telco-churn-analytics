with source as (
    select * from {{ source('raw', 'telco_churn') }}
)
select
    customerID                                             as customer_id,
    gender,
    case when SeniorCitizen = '1' then 'Yes' else 'No' end as senior_citizen,
    Partner                                                as partner,
    Dependents                                             as dependents,
    cast(tenure as integer)                                as tenure,
    Contract                                               as contract,
    PaperlessBilling                                       as paperless_billing,
    PaymentMethod                                          as payment_method,
    PhoneService                                           as phone_service,
    MultipleLines                                          as multiple_lines,
    InternetService                                        as internet_service,
    OnlineSecurity                                         as online_security,
    OnlineBackup                                           as online_backup,
    DeviceProtection                                       as device_protection,
    TechSupport                                            as tech_support,
    StreamingTV                                            as streaming_tv,
    StreamingMovies                                        as streaming_movies,
    cast(MonthlyCharges as double)                         as monthly_charges,
    coalesce(try_cast(TotalCharges as double), 0)          as total_charges,
    Churn                                                  as churn,
    case when Churn = 'Yes' then 1 else 0 end              as churn_flag
from source
