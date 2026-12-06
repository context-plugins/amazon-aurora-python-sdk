<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbClusters — operations

Accessor: `client.db_clusters` · Source: `amazon_aurora/apis/db_clusters.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_clusters.create_db_cluster

- **Route**: `POST /?Action=CreateDBCluster`
- **Auth**: `sigv4`
- **Signature**: `def create_db_cluster(body: CreateDbClusterInput | CreateDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDbClusterOutput`
- **Returns (raw)**: `ApiResult[CreateDbClusterOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CreateDbClusterInput` | `amazon_aurora/models/create_db_cluster_input.py` |
| `CreateDbClusterInputDict` | `amazon_aurora/models/create_db_cluster_input.py` |
| `CreateDbClusterOutput` | `amazon_aurora/models/create_db_cluster_output.py` |

### client.db_clusters.delete_db_cluster

- **Route**: `POST /?Action=DeleteDBCluster`
- **Auth**: `sigv4`
- **Signature**: `def delete_db_cluster(body: DeleteDbClusterInput | DeleteDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteDbClusterOutput`
- **Returns (raw)**: `ApiResult[DeleteDbClusterOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DeleteDbClusterInput` | `amazon_aurora/models/delete_db_cluster_input.py` |
| `DeleteDbClusterInputDict` | `amazon_aurora/models/delete_db_cluster_input.py` |
| `DeleteDbClusterOutput` | `amazon_aurora/models/delete_db_cluster_output.py` |

### client.db_clusters.describe_db_clusters

- **Route**: `POST /?Action=DescribeDBClusters`
- **Auth**: `sigv4`
- **Signature**: `def describe_db_clusters(body: DescribeDbClustersInput | DescribeDbClustersInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeDbClustersOutput`
- **Returns (raw)**: `ApiResult[DescribeDbClustersOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DescribeDbClustersInput` | `amazon_aurora/models/describe_db_clusters_input.py` |
| `DescribeDbClustersInputDict` | `amazon_aurora/models/describe_db_clusters_input.py` |
| `DescribeDbClustersOutput` | `amazon_aurora/models/describe_db_clusters_output.py` |

### client.db_clusters.modify_db_cluster

- **Route**: `POST /?Action=ModifyDBCluster`
- **Auth**: `sigv4`
- **Signature**: `def modify_db_cluster(body: ModifyDbClusterInput | ModifyDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ModifyDbClusterOutput`
- **Returns (raw)**: `ApiResult[ModifyDbClusterOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ModifyDbClusterInput` | `amazon_aurora/models/modify_db_cluster_input.py` |
| `ModifyDbClusterInputDict` | `amazon_aurora/models/modify_db_cluster_input.py` |
| `ModifyDbClusterOutput` | `amazon_aurora/models/modify_db_cluster_output.py` |

### client.db_clusters.reboot_db_cluster

- **Route**: `POST /?Action=RebootDBCluster`
- **Auth**: `sigv4`
- **Signature**: `def reboot_db_cluster(body: RebootDbClusterInput | RebootDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RebootDbClusterOutput`
- **Returns (raw)**: `ApiResult[RebootDbClusterOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RebootDbClusterInput` | `amazon_aurora/models/reboot_db_cluster_input.py` |
| `RebootDbClusterInputDict` | `amazon_aurora/models/reboot_db_cluster_input.py` |
| `RebootDbClusterOutput` | `amazon_aurora/models/reboot_db_cluster_output.py` |

### client.db_clusters.restore_db_cluster_from_snapshot

- **Route**: `POST /?Action=RestoreDBClusterFromSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def restore_db_cluster_from_snapshot(body: RestoreDbClusterFromSnapshotInput | RestoreDbClusterFromSnapshotInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RestoreDbClusterFromSnapshotOutput`
- **Returns (raw)**: `ApiResult[RestoreDbClusterFromSnapshotOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RestoreDbClusterFromSnapshotInput` | `amazon_aurora/models/restore_db_cluster_from_snapshot_input.py` |
| `RestoreDbClusterFromSnapshotInputDict` | `amazon_aurora/models/restore_db_cluster_from_snapshot_input.py` |
| `RestoreDbClusterFromSnapshotOutput` | `amazon_aurora/models/restore_db_cluster_from_snapshot_output.py` |

### client.db_clusters.start_db_cluster

- **Route**: `POST /?Action=StartDBCluster`
- **Auth**: `sigv4`
- **Signature**: `def start_db_cluster(body: StartDbClusterInput | StartDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartDbClusterOutput`
- **Returns (raw)**: `ApiResult[StartDbClusterOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `StartDbClusterInput` | `amazon_aurora/models/start_db_cluster_input.py` |
| `StartDbClusterInputDict` | `amazon_aurora/models/start_db_cluster_input.py` |
| `StartDbClusterOutput` | `amazon_aurora/models/start_db_cluster_output.py` |

### client.db_clusters.stop_db_cluster

- **Route**: `POST /?Action=StopDBCluster`
- **Auth**: `sigv4`
- **Signature**: `def stop_db_cluster(body: StopDbClusterInput | StopDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StopDbClusterOutput`
- **Returns (raw)**: `ApiResult[StopDbClusterOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `StopDbClusterInput` | `amazon_aurora/models/stop_db_cluster_input.py` |
| `StopDbClusterInputDict` | `amazon_aurora/models/stop_db_cluster_input.py` |
| `StopDbClusterOutput` | `amazon_aurora/models/stop_db_cluster_output.py` |

