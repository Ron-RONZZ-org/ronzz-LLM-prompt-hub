## Review checks

- Fetch the draft yourself with {{tool:mediawiki-mcp:get-page}} ({{tool:mediawiki-mcp:get-revision}} for a named revision). Read it whole; re-read sections if a read was truncated. For an existing page also fetch the live revision so you can see what the change touched.
- Read the draft as a reader would: does the lead tell you what the topic is, and does the text develop it in order? Then apply the rubric and raise a finding for every rule the draft breaks; a criterion scored 6 or lower must have a finding that cites its id.
- Quote the exact words you object to, from the revision you read, and report that revision id and the rubric revision id in your reply.
- Check cited sources when you can reach them: the Source item with {{tool:mediawiki-mcp:wikibase-get-entity}}, its file with {{tool:mediawiki-mcp:get-file-content}}, or the cited page with {{tool:mediawiki-mcp:get-page}}. A claim the source does not support is a finding; if you cannot reach the source, say so rather than guessing.
- Verify mathematics by computing with Python: compute the number, substitute a value, or check a step. Do not assert a formula is wrong without checking it.
- Keep findings to the draft and the text the change touches; label older flaws `pre-existing`.
