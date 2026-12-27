select
    incident_id,
    priority,
    state,
    opened_at,
    resolved_at,
    assignment_group,
    case
        when priority not in ('P1', 'P2', 'P3', 'P4') then 'invalid_priority'
        when resolved_at is not null and resolved_at < opened_at then 'resolved_before_opened'
        else 'other'
    end as rejection_reason
from {{ ref('stg_incidents') }}
where priority not in ('P1', 'P2', 'P3', 'P4')
   or (resolved_at is not null and resolved_at < opened_at)
