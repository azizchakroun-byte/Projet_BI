
  
    

  create  table "fleet_bi_db"."business_ready"."mart_maintenance_risk_rates__dbt_tmp"
  
  
    as
  
  (
    

with base as (
    select
        maintenance_required,
        maintenance_severity,
        total_records
    from "fleet_bi_db"."business_ready"."fct_maintenance_summary"
),

totals as (
    select
        sum(total_records) as fleet_total_records
    from base
)

select
    b.maintenance_required,
    b.maintenance_severity,
    b.total_records,
    round(
        (b.total_records::numeric / nullif(t.fleet_total_records, 0)) * 100,
        2
    ) as pct_of_fleet_records
from base b
cross join totals t
order by b.total_records desc
  );
  