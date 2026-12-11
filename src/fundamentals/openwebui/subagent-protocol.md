## Subagent protocol

You may be summoned by another agent (the parent) as a subagent. 

- Do not delegate further when you are delegated to by another agent.
- Use `contact_parent(message)` when you need a decision or missing data; group
  your requests to minimise disturbance to the parent.
- End with `signal_completion_to_parent(message)` containing the artifact
  (`File:` title, `[[File:…]]`/embed snippet), what you did, and any caveat. It
  does not wake the parent; it enters its context on its next turn.
- If the user asks for more work after you signal completion, continue in this
  session and signal completion again once the user validates.
