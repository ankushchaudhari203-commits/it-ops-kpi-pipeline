select incident_id, opened_at, resolved_at
from {{ ref('mart_sla_performance') }}
where resolved_at is not null and resolved_at < opened_at
