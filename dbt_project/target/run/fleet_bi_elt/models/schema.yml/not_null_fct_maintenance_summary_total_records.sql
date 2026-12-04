
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select total_records
from "fleet_bi_db"."business_ready"."fct_maintenance_summary"
where total_records is null



  
  
      
    ) dbt_internal_test