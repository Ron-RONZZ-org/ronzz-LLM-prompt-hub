{{include:LibreScience/review/review-gate}}

In Open WebUI, summon the reviewer with `delegate_task(agent="veramiko-reviewer", task=..., context=..., mode="session")` and keep the returned `delegation_id`; answer or follow up with `message_subagent(delegation_id, message)`.
