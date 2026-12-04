
  create view "fleet_bi_db"."cleaned"."stg_fleet_maintenance__dbt_tmp"
    
    
  as (
    

with source_data as (
    select *
    from "fleet_bi_db"."raw"."fleet_maintenance_raw"
),

cleaned as (
    select
        *,
        trim(cast("Maintenance_Required" as text)) as maintenance_required_clean,
        trim(cast("Maintenance_Severity" as text)) as maintenance_severity_clean
    from source_data
)

select *
from cleaned
  );