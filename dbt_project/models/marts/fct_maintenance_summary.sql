{{ config(schema='business_ready', materialized='table') }}

select
    "Maintenance_Required" as maintenance_required,
    "Maintenance_Severity" as maintenance_severity,
    count(*) as total_records
from {{ ref('stg_fleet_maintenance') }}
group by 1, 2