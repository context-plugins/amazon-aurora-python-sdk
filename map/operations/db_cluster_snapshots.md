<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbClusterSnapshots — operations

Accessor: `client.db_cluster_snapshots` · Source: `amazon_aurora/apis/db_cluster_snapshots.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_cluster_snapshots.create_db_cluster_snapshot

- **Route**: `POST /?Action=CreateDBClusterSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def create_db_cluster_snapshot(body: CreateDbClusterSnapshotInput | CreateDbClusterSnapshotInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDbClusterSnapshotOutput`
- **Returns (raw)**: `ApiResult[CreateDbClusterSnapshotOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CreateDbClusterSnapshotInput` | `amazon_aurora/models/create_db_cluster_snapshot_input.py` |
| `CreateDbClusterSnapshotInputDict` | `amazon_aurora/models/create_db_cluster_snapshot_input.py` |
| `CreateDbClusterSnapshotOutput` | `amazon_aurora/models/create_db_cluster_snapshot_output.py` |

### client.db_cluster_snapshots.delete_db_cluster_snapshot

- **Route**: `POST /?Action=DeleteDBClusterSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def delete_db_cluster_snapshot(body: DeleteDbClusterSnapshotInput | DeleteDbClusterSnapshotInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteDbClusterSnapshotOutput`
- **Returns (raw)**: `ApiResult[DeleteDbClusterSnapshotOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DeleteDbClusterSnapshotInput` | `amazon_aurora/models/delete_db_cluster_snapshot_input.py` |
| `DeleteDbClusterSnapshotInputDict` | `amazon_aurora/models/delete_db_cluster_snapshot_input.py` |
| `DeleteDbClusterSnapshotOutput` | `amazon_aurora/models/delete_db_cluster_snapshot_output.py` |

### client.db_cluster_snapshots.describe_db_cluster_snapshots

- **Route**: `POST /?Action=DescribeDBClusterSnapshots`
- **Auth**: `sigv4`
- **Signature**: `def describe_db_cluster_snapshots(body: DescribeDbClusterSnapshotsInput | DescribeDbClusterSnapshotsInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeDbClusterSnapshotsOutput`
- **Returns (raw)**: `ApiResult[DescribeDbClusterSnapshotsOutput, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DescribeDbClusterSnapshotsInput` | `amazon_aurora/models/describe_db_cluster_snapshots_input.py` |
| `DescribeDbClusterSnapshotsInputDict` | `amazon_aurora/models/describe_db_cluster_snapshots_input.py` |
| `DescribeDbClusterSnapshotsOutput` | `amazon_aurora/models/describe_db_cluster_snapshots_output.py` |

