# From a function to a review procedure

Give the next builder [the operation](tool.py), its fixed [arithmetic dependency](../Chapter24/assess.py), [the descriptor](descriptor.json) and a public [example](request.json). Keep the independent [caller](review.py) on the reviewer's side. The toy wrapper in this chapter is a local teaching interface. No MCP server is installed or registered.

## What must survive the transfer

| Owner | Responsibility | Evidence to keep |
|---|---|---|
| Reviewer | Select a snapshot and version, choose acceptable evidence, reserve an unfamiliar case | Exact arguments and signed expectation |
| Host | Expose only the intended operation, assign a fresh attempt id and retain the original pairing | Dispatch, delivery, deadline and check result |
| Tool | Compute one finding from supplied data, or refuse for a specific reason | Branch-specific result |
| Assistant | Explain the result within its scope and identify unresolved facts | A statement the reviewer can dispute |
| Technician | Decide whether to spend the retrieval | Separate decision with a named owner |

Preserve versions at two levels. The row's version selects the evidence rule. A future transport may have its own protocol version and request identifier. Changing one must never silently change the other.

## Three tests for the next adapter

1. Give it Oak under v2 with the strong but late citation in P1. A valid object must still fail the evidence check.
2. Inject no delivery, then a late reply under an earlier id. Neither event can make the current analysis OPEN. Keep a new attempt separate.
3. Give it an explicit unsupported version. The client should see a checked refusal. Removing the version field instead must stop the request at admission.

A reusable procedure can direct an assistant to ask for the task, call the operation and retain a disagreement. It cannot revoke a host permission. In Chapter 26 compare the same procedure under two different sets of available tools. Start with local synthetic records. Do not give the procedure an archive credential or a device endpoint.
