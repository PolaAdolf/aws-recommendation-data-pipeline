# Incident: inference authorization failure

**Status:** Root cause identified; remediation blocked by assigned lab permissions. No recovery observed.

## Detection and impact

The infrastructure was healthy and S3 received streaming objects. Inspecting the content of a selected object revealed that recommendation and similarity fields contained HTTP 403 error messages rather than product lists. All 14 records in that file had both error types.

## Root cause

Read-only inspection established:
- Function URL authentication type was NONE.
- The existing resource policy granted lambda:InvokeFunctionUrl.
- The response identified missing lambda:InvokeFunction permission.
- Transformation code used unsigned HTTP requests, parsed response JSON without checking HTTP status, and marked the record Ok regardless of inference failure.

AWS documentation specifies that new Function URLs require both permissions starting October 2025. This explains the observed incompatibility. The exact history of the course template was not established.

## Resolution attempt

A targeted resource-policy change was attempted but rejected by the lab IAM role. Console policy editing was also rejected. No permissions were changed, security controls bypassed, or infrastructure destroyed. The grade subsequently showed 100%; this does not prove inference success.

## Recommended remediation

For the temporary course lab, the lab administrator should correct the supplied function policy or provide an authorized alternate invocation path. For a production design, prefer authenticated service invocation and least-privilege permissions scoped to the designated caller, rather than public access.

After an authorized fix:
1. Verify an inference request returns a successful HTTP response and the expected output schema.
2. Validate both recommendation arrays, item IDs, and error semantics.
3. Confirm new streaming records succeed; previously stored failures require explicit reprocessing.
4. Benchmark latency and throughput separately.
5. Add alarms for semantic inference failures and a replay/quarantine strategy.

## Engineering lesson

Infrastructure status, successful function execution, and object delivery are necessary but insufficient. Monitor outcome validity and fail closed when dependencies fail.

Official reference: [Control access to Lambda Function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html).
