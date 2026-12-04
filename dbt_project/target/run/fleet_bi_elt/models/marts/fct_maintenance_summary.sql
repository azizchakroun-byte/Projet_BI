
  
    

  create  table "fleet_bi_db"."business_ready"."fct_maintenance_summary__dbt_tmp"
  
  
    as
  
  (
    

select
    "Maintenance_Required" as maintenance_required,
    "Maintenance_Severity" as maintenance_severity,
    count(*) as total_records
from "fleet_bi_db"."cleaned"."stg_fleet_maintenance"
group by 1, 2
  );
  