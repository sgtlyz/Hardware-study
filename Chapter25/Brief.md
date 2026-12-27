# Commission 02 · One row in, one finding out

**For the builder** · A technician has time to retrieve a single clip. The assistant will propose a call. The technician needs a defensible frame citation before choosing what to retrieve. An impressive peak on the wrong frame would cost the view of the approach.

Start from [last week's brief](../Chapter24/Brief.md) and [its amendment](../Chapter24/Handoff.md). I will supply one synthetic row and a version. Build one local operation named `assess_alignment(row, version)`. Return a JSON-compatible result. You may reuse the Chapter 24 arithmetic. Explain the assumptions the tool cannot check.

## What is yours to choose

Choose the language, internal algorithm and any witness the applicable rule allows. Choose a lead when several are possible. Keep the five-slot model intact. No file path, URL, retrieval, logging of raw rows to external services, control action or decision about participation belongs in this operation.

**Before coding**, send two transcripts that differ only in the rule version and an example that no increase in clock precision could resolve. Mark a failure that must reach the caller instead of being converted into a finding.

## What the caller will enforce

[descriptor.json](descriptor.json) describes the function, with separate JSON Schema 2020-12 objects for its arguments and result. The small teaching wrapper carries one request per process. The function does not interpret the wrapper.

~~~json
{"id":"example-01","args":{"row":["Oak","A","um","828","911","?","952","882"],"version":"v2"}}
~~~

- Require a nonempty string id and exactly the two arguments. Row is an array of strings. Version is a string. Reject added arguments or wrong types before dispatch. Preserve each request verbatim in the caller's notes. Use a new id for each attempt.
- Let a well-typed but unsupported request reach the tool. Follow the signed order of reasons, starting with version. A row with the wrong number of strings earns a fields refusal. A supported analysis with too little evidence earns OPEN. A timeout produces no finding.
- For a normal delivery return the id and a single result object. Keep all time and micrometre fields as integer tokens. Reject duplicated keys at decode time. The Python wrapper is intentionally stricter here than JSON Schema's mathematical integer type.
- The caller will examine meaning separately. The tool cannot request a second call or grant itself any additional authority.

## First acceptance test

Use [request.json](request.json). The cited lower bound must be local to the chosen frame. The two endpoints describe the whole window. Demonstrate a refusal and a case with several permissible replies. Provide one command that can be executed offline. I will retain the private comparison. Do not ask for its answers.
