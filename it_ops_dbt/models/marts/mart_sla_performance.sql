select
    incident_id,
    priority,
    category,
    assignment_group,
    state,
    opened_at,
    resolved_at,
    sla_target_hours,
    reassignment_count,
    date_diff('minute', opened_at, resolved_at) / 60.0 as resolution_hours,
    case
        when resolved_at is not null
             and (date_diff('minute', opened_at, resolved_at) / 60.0) > sla_target_hours
        then 1 else 0
    end as is_sla_breached,
    case when reassignment_count = 0 then 1 else 0 end as is_first_touch
from {{ ref('stg_incidents') }}
where priority in ('P1', 'P2', 'P3', 'P4')
  and (resolved_at is null or resolved_at >= opened_at)
