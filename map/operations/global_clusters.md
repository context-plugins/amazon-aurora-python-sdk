<!-- Generated file — do not edit; regenerated with the SDK. -->

# GlobalClusters — operations

Accessor: `client.global_clusters` · Source: `amazon_aurora/apis/global_clusters.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.global_clusters.create_global_cluster

- **Route**: `POST /?Action=CreateGlobalCluster`
- **Auth**: `sigv4`
- **Signature**: `def create_global_cluster(body: CreateGlobalClusterInput | CreateGlobalClusterInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateGlobalClusterOutput`
- **Returns (raw)**: `ApiResult[CreateGlobalClusterOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CreateGlobalClusterInput` | `amazon_aurora/models/create_global_cluster_input.py` |
| `CreateGlobalClusterInputDict` | `amazon_aurora/models/create_global_cluster_input.py` |
| `CreateGlobalClusterOutput` | `amazon_aurora/models/create_global_cluster_output.py` |

### client.global_clusters.delete_global_cluster

- **Route**: `POST /?Action=DeleteGlobalCluster`
- **Auth**: `sigv4`
- **Signature**: `def delete_global_cluster(body: DeleteGlobalClusterInput | DeleteGlobalClusterInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteGlobalClusterOutput`
- **Returns (raw)**: `ApiResult[DeleteGlobalClusterOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DeleteGlobalClusterInput` | `amazon_aurora/models/delete_global_cluster_input.py` |
| `DeleteGlobalClusterInputDict` | `amazon_aurora/models/delete_global_cluster_input.py` |
| `DeleteGlobalClusterOutput` | `amazon_aurora/models/delete_global_cluster_output.py` |

### client.global_clusters.describe_global_clusters

- **Route**: `POST /?Action=DescribeGlobalClusters`
- **Auth**: `sigv4`
- **Signature**: `def describe_global_clusters(body: DescribeGlobalClustersInput | DescribeGlobalClustersInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeGlobalClustersOutput`
- **Returns (raw)**: `ApiResult[DescribeGlobalClustersOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DescribeGlobalClustersInput` | `amazon_aurora/models/describe_global_clusters_input.py` |
| `DescribeGlobalClustersInputDict` | `amazon_aurora/models/describe_global_clusters_input.py` |
| `DescribeGlobalClustersOutput` | `amazon_aurora/models/describe_global_clusters_output.py` |

