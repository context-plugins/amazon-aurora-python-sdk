<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbInstances — operations

Accessor: `client.db_instances` · Source: `amazon_aurora/apis/db_instances.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_instances.create_db_instance

- **Route**: `POST /?Action=CreateDBInstance`
- **Auth**: `sigv4`
- **Signature**: `def create_db_instance(body: CreateDbInstanceInput | CreateDbInstanceInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDbInstanceOutput`
- **Returns (raw)**: `ApiResult[CreateDbInstanceOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CreateDbInstanceInput` | `amazon_aurora/models/create_db_instance_input.py` |
| `CreateDbInstanceInputDict` | `amazon_aurora/models/create_db_instance_input.py` |
| `CreateDbInstanceOutput` | `amazon_aurora/models/create_db_instance_output.py` |

### client.db_instances.delete_db_instance

- **Route**: `POST /?Action=DeleteDBInstance`
- **Auth**: `sigv4`
- **Signature**: `def delete_db_instance(body: DeleteDbInstanceInput | DeleteDbInstanceInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteDbInstanceOutput`
- **Returns (raw)**: `ApiResult[DeleteDbInstanceOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DeleteDbInstanceInput` | `amazon_aurora/models/delete_db_instance_input.py` |
| `DeleteDbInstanceInputDict` | `amazon_aurora/models/delete_db_instance_input.py` |
| `DeleteDbInstanceOutput` | `amazon_aurora/models/delete_db_instance_output.py` |

### client.db_instances.describe_db_instances

- **Route**: `POST /?Action=DescribeDBInstances`
- **Auth**: `sigv4`
- **Signature**: `def describe_db_instances(body: DescribeDbInstancesInput | DescribeDbInstancesInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeDbInstancesOutput`
- **Returns (raw)**: `ApiResult[DescribeDbInstancesOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DescribeDbInstancesInput` | `amazon_aurora/models/describe_db_instances_input.py` |
| `DescribeDbInstancesInputDict` | `amazon_aurora/models/describe_db_instances_input.py` |
| `DescribeDbInstancesOutput` | `amazon_aurora/models/describe_db_instances_output.py` |

