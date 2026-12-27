with ranked as (
    select
        incident_id,
        cast(opened_at as timestamp) as opened_at,
        cast(resolved_at as timestamp) as resolved_at,
        priority,
        category,
        coalesce(assignment_group, 'Unassigned') as assignment_group,
        state,
        sla_target_hours,
        reassignment_count,
        caller_department,
        row_number() over (partition by incident_id order by opened_at desc) as rn
    from {{ source('raw', 'raw_incidents') }}
)
select * exclude (rn)
from ranked
where rn = 1
