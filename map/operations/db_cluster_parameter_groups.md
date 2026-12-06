<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbClusterParameterGroups — operations

Accessor: `client.db_cluster_parameter_groups` · Source: `amazon_aurora/apis/db_cluster_parameter_groups.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_cluster_parameter_groups.create_db_cluster_parameter_group

- **Route**: `POST /?Action=CreateDBClusterParameterGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_db_cluster_parameter_group(body: CreateDbClusterParameterGroupInput | CreateDbClusterParameterGroupInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDbClusterParameterGroupOutput`
- **Returns (raw)**: `ApiResult[CreateDbClusterParameterGroupOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CreateDbClusterParameterGroupInput` | `amazon_aurora/models/create_db_cluster_parameter_group_input.py` |
| `CreateDbClusterParameterGroupInputDict` | `amazon_aurora/models/create_db_cluster_parameter_group_input.py` |
| `CreateDbClusterParameterGroupOutput` | `amazon_aurora/models/create_db_cluster_parameter_group_output.py` |

### client.db_cluster_parameter_groups.describe_db_cluster_parameter_groups

- **Route**: `POST /?Action=DescribeDBClusterParameterGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_db_cluster_parameter_groups(body: DescribeDbClusterParameterGroupsInput | DescribeDbClusterParameterGroupsInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeDbClusterParameterGroupsOutput`
- **Returns (raw)**: `ApiResult[DescribeDbClusterParameterGroupsOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DescribeDbClusterParameterGroupsInput` | `amazon_aurora/models/describe_db_cluster_parameter_groups_input.py` |
| `DescribeDbClusterParameterGroupsInputDict` | `amazon_aurora/models/describe_db_cluster_parameter_groups_input.py` |
| `DescribeDbClusterParameterGroupsOutput` | `amazon_aurora/models/describe_db_cluster_parameter_groups_output.py` |

