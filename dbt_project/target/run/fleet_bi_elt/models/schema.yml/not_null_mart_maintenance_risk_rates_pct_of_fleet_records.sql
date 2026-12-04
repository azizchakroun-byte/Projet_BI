
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select pct_of_fleet_records
from "fleet_bi_db"."business_ready"."mart_maintenance_risk_rates"
where pct_of_fleet_records is null



  
  
      
    ) dbt_internal_test