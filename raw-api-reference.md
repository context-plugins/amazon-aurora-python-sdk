# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonAuroraClient](amazon_aurora/client.py)

## DbClusterEndpoints

> Source: [DbClusterEndpoints](amazon_aurora/apis/db_cluster_endpoints.py)

<details>
<summary><code>def create_db_cluster_endpoint(body: CreateDbClusterEndpointInput | CreateDbClusterEndpointInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDbClusterEndpointOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new custom endpoint and associates it with an Amazon Aurora DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_endpoints.with_raw_response.create_db_cluster_endpoint(
    CreateDbClusterEndpointInput(
        db_cluster_identifier="my-aurora-cluster",
        db_cluster_endpoint_identifier="my-custom-endpoint",
        endpoint_type=EndpointType.READER,
        static_members=["my-aurora-instance-1"],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbClusterEndpointOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_cluster_endpoints.with_raw_response.create_db_cluster_endpoint(
    CreateDbClusterEndpointInput(
        db_cluster_identifier="my-aurora-cluster",
        db_cluster_endpoint_identifier="my-custom-endpoint",
        endpoint_type=EndpointType.READER,
        static_members=["my-aurora-instance-1"],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbClusterEndpointOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateDbClusterEndpointInput](amazon_aurora/models/create_db_cluster_endpoint_input.py) \| [CreateDbClusterEndpointInputDict](amazon_aurora/models/create_db_cluster_endpoint_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[CreateDbClusterEndpointOutput](amazon_aurora/models/create_db_cluster_endpoint_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDbClusterEndpointOutput](amazon_aurora/models/create_db_cluster_endpoint_output.py)</code> -- DB cluster endpoint created successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_endpoints(body: DescribeDbClusterEndpointsInput | DescribeDbClusterEndpointsInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDbClusterEndpointsOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about endpoints for an Amazon Aurora DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_endpoints.with_raw_response.describe_db_cluster_endpoints(
    DescribeDbClusterEndpointsInput(db_cluster_identifier="my-aurora-cluster", max_records=20)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbClusterEndpointsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_cluster_endpoints.with_raw_response.describe_db_cluster_endpoints(
    DescribeDbClusterEndpointsInput(db_cluster_identifier="my-aurora-cluster", max_records=20)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbClusterEndpointsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeDbClusterEndpointsInput](amazon_aurora/models/describe_db_cluster_endpoints_input.py) \| [DescribeDbClusterEndpointsInputDict](amazon_aurora/models/describe_db_cluster_endpoints_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DescribeDbClusterEndpointsOutput](amazon_aurora/models/describe_db_cluster_endpoints_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDbClusterEndpointsOutput](amazon_aurora/models/describe_db_cluster_endpoints_output.py)</code> -- DB cluster endpoints described successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## DbClusterParameterGroups

> Source: [DbClusterParameterGroups](amazon_aurora/apis/db_cluster_parameter_groups.py)

<details>
<summary><code>def create_db_cluster_parameter_group(body: CreateDbClusterParameterGroupInput | CreateDbClusterParameterGroupInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDbClusterParameterGroupOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new DB cluster parameter group. Parameters in a DB cluster parameter group apply to all of the instances in a DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_groups.with_raw_response.create_db_cluster_parameter_group(
    CreateDbClusterParameterGroupInput(
        db_cluster_parameter_group_name="my-aurora-pg-params",
        db_parameter_group_family="aurora-postgresql15",
        description="Custom parameter group for Aurora PostgreSQL",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbClusterParameterGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_cluster_parameter_groups.with_raw_response.create_db_cluster_parameter_group(
    CreateDbClusterParameterGroupInput(
        db_cluster_parameter_group_name="my-aurora-pg-params",
        db_parameter_group_family="aurora-postgresql15",
        description="Custom parameter group for Aurora PostgreSQL",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbClusterParameterGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateDbClusterParameterGroupInput](amazon_aurora/models/create_db_cluster_parameter_group_input.py) \| [CreateDbClusterParameterGroupInputDict](amazon_aurora/models/create_db_cluster_parameter_group_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[CreateDbClusterParameterGroupOutput](amazon_aurora/models/create_db_cluster_parameter_group_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDbClusterParameterGroupOutput](amazon_aurora/models/create_db_cluster_parameter_group_output.py)</code> -- DB cluster parameter group created successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_parameter_groups(body: DescribeDbClusterParameterGroupsInput | DescribeDbClusterParameterGroupsInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDbClusterParameterGroupsOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DBClusterParameterGroup descriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_groups.with_raw_response.describe_db_cluster_parameter_groups(
    DescribeDbClusterParameterGroupsInput(max_records=20)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbClusterParameterGroupsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_cluster_parameter_groups.with_raw_response.describe_db_cluster_parameter_groups(
    DescribeDbClusterParameterGroupsInput(max_records=20)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbClusterParameterGroupsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeDbClusterParameterGroupsInput](amazon_aurora/models/describe_db_cluster_parameter_groups_input.py) \| [DescribeDbClusterParameterGroupsInputDict](amazon_aurora/models/describe_db_cluster_parameter_groups_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DescribeDbClusterParameterGroupsOutput](amazon_aurora/models/describe_db_cluster_parameter_groups_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDbClusterParameterGroupsOutput](amazon_aurora/models/describe_db_cluster_parameter_groups_output.py)</code> -- DB cluster parameter groups described successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## DbClusterSnapshots

> Source: [DbClusterSnapshots](amazon_aurora/apis/db_cluster_snapshots.py)

<details>
<summary><code>def create_db_cluster_snapshot(body: CreateDbClusterSnapshotInput | CreateDbClusterSnapshotInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDbClusterSnapshotOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a snapshot of a DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_snapshots.with_raw_response.create_db_cluster_snapshot(
    CreateDbClusterSnapshotInput(
        db_cluster_snapshot_identifier="my-cluster-snapshot",
        db_cluster_identifier="my-aurora-cluster",
        tags=[TagModel(key="Purpose", value="Backup")],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_cluster_snapshots.with_raw_response.create_db_cluster_snapshot(
    CreateDbClusterSnapshotInput(
        db_cluster_snapshot_identifier="my-cluster-snapshot",
        db_cluster_identifier="my-aurora-cluster",
        tags=[TagModel(key="Purpose", value="Backup")],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateDbClusterSnapshotInput](amazon_aurora/models/create_db_cluster_snapshot_input.py) \| [CreateDbClusterSnapshotInputDict](amazon_aurora/models/create_db_cluster_snapshot_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[CreateDbClusterSnapshotOutput](amazon_aurora/models/create_db_cluster_snapshot_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDbClusterSnapshotOutput](amazon_aurora/models/create_db_cluster_snapshot_output.py)</code> -- DB cluster snapshot created successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_cluster_snapshot(body: DeleteDbClusterSnapshotInput | DeleteDbClusterSnapshotInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDbClusterSnapshotOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a DB cluster snapshot. If the snapshot is being copied, the copy operation is terminated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_snapshots.with_raw_response.delete_db_cluster_snapshot(
    DeleteDbClusterSnapshotInput(db_cluster_snapshot_identifier="my-cluster-snapshot")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDbClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_cluster_snapshots.with_raw_response.delete_db_cluster_snapshot(
    DeleteDbClusterSnapshotInput(db_cluster_snapshot_identifier="my-cluster-snapshot")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDbClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteDbClusterSnapshotInput](amazon_aurora/models/delete_db_cluster_snapshot_input.py) \| [DeleteDbClusterSnapshotInputDict](amazon_aurora/models/delete_db_cluster_snapshot_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DeleteDbClusterSnapshotOutput](amazon_aurora/models/delete_db_cluster_snapshot_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDbClusterSnapshotOutput](amazon_aurora/models/delete_db_cluster_snapshot_output.py)</code> -- DB cluster snapshot deleted successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_snapshots(body: DescribeDbClusterSnapshotsInput | DescribeDbClusterSnapshotsInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDbClusterSnapshotsOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about DB cluster snapshots.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_snapshots.with_raw_response.describe_db_cluster_snapshots(
    DescribeDbClusterSnapshotsInput(db_cluster_identifier="my-aurora-cluster", max_records=20)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbClusterSnapshotsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_cluster_snapshots.with_raw_response.describe_db_cluster_snapshots(
    DescribeDbClusterSnapshotsInput(db_cluster_identifier="my-aurora-cluster", max_records=20)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbClusterSnapshotsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeDbClusterSnapshotsInput](amazon_aurora/models/describe_db_cluster_snapshots_input.py) \| [DescribeDbClusterSnapshotsInputDict](amazon_aurora/models/describe_db_cluster_snapshots_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DescribeDbClusterSnapshotsOutput](amazon_aurora/models/describe_db_cluster_snapshots_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDbClusterSnapshotsOutput](amazon_aurora/models/describe_db_cluster_snapshots_output.py)</code> -- DB cluster snapshots described successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## DbClusters

> Source: [DbClusters](amazon_aurora/apis/db_clusters.py)

<details>
<summary><code>def create_db_cluster(body: CreateDbClusterInput | CreateDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDbClusterOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon Aurora DB cluster. You can use the ReplicationSourceIdentifier parameter to create an Amazon Aurora DB cluster as a read replica of another DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_clusters.with_raw_response.create_db_cluster(
    CreateDbClusterInput(
        db_cluster_identifier="my-aurora-cluster",
        engine=Engine.AURORA_POSTGRESQL,
        engine_version="15.3",
        master_username="admin",
        master_user_password="MyPassword123!",
        database_name="mydb",
        db_subnet_group_name="my-subnet-group",
        vpc_security_group_ids=["sg-12345678"],
        backup_retention_period=7,
        tags=[TagModel(key="Environment", value="Production")],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_clusters.with_raw_response.create_db_cluster(
    CreateDbClusterInput(
        db_cluster_identifier="my-aurora-cluster",
        engine=Engine.AURORA_POSTGRESQL,
        engine_version="15.3",
        master_username="admin",
        master_user_password="MyPassword123!",
        database_name="mydb",
        db_subnet_group_name="my-subnet-group",
        vpc_security_group_ids=["sg-12345678"],
        backup_retention_period=7,
        tags=[TagModel(key="Environment", value="Production")],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateDbClusterInput](amazon_aurora/models/create_db_cluster_input.py) \| [CreateDbClusterInputDict](amazon_aurora/models/create_db_cluster_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[CreateDbClusterOutput](amazon_aurora/models/create_db_cluster_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDbClusterOutput](amazon_aurora/models/create_db_cluster_output.py)</code> -- DB cluster created successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_cluster(body: DeleteDbClusterInput | DeleteDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDbClusterOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously provisioned DB cluster. When you delete a DB cluster, all automated backups for that DB cluster are deleted and can't be recovered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_clusters.with_raw_response.delete_db_cluster(
    DeleteDbClusterInput(db_cluster_identifier="my-aurora-cluster", skip_final_snapshot=True)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_clusters.with_raw_response.delete_db_cluster(
    DeleteDbClusterInput(db_cluster_identifier="my-aurora-cluster", skip_final_snapshot=True)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteDbClusterInput](amazon_aurora/models/delete_db_cluster_input.py) \| [DeleteDbClusterInputDict](amazon_aurora/models/delete_db_cluster_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DeleteDbClusterOutput](amazon_aurora/models/delete_db_cluster_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDbClusterOutput](amazon_aurora/models/delete_db_cluster_output.py)</code> -- DB cluster deleted successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_clusters(body: DescribeDbClustersInput | DescribeDbClustersInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDbClustersOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about provisioned Amazon Aurora DB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_clusters.with_raw_response.describe_db_clusters(DescribeDbClustersInput(max_records=20))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbClustersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_clusters.with_raw_response.describe_db_clusters(DescribeDbClustersInput(max_records=20))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbClustersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeDbClustersInput](amazon_aurora/models/describe_db_clusters_input.py) \| [DescribeDbClustersInputDict](amazon_aurora/models/describe_db_clusters_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DescribeDbClustersOutput](amazon_aurora/models/describe_db_clusters_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDbClustersOutput](amazon_aurora/models/describe_db_clusters_output.py)</code> -- DB clusters described successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_cluster(body: ModifyDbClusterInput | ModifyDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ModifyDbClusterOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies settings for a DB cluster. You can change one or more database configuration parameters by specifying these parameters and the new values in the request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_clusters.with_raw_response.modify_db_cluster(
    ModifyDbClusterInput(db_cluster_identifier="my-aurora-cluster", backup_retention_period=14, apply_immediately=True)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ModifyDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_clusters.with_raw_response.modify_db_cluster(
    ModifyDbClusterInput(db_cluster_identifier="my-aurora-cluster", backup_retention_period=14, apply_immediately=True)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ModifyDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ModifyDbClusterInput](amazon_aurora/models/modify_db_cluster_input.py) \| [ModifyDbClusterInputDict](amazon_aurora/models/modify_db_cluster_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[ModifyDbClusterOutput](amazon_aurora/models/modify_db_cluster_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ModifyDbClusterOutput](amazon_aurora/models/modify_db_cluster_output.py)</code> -- DB cluster modified successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_db_cluster(body: RebootDbClusterInput | RebootDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RebootDbClusterOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reboots an Amazon Aurora DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_clusters.with_raw_response.reboot_db_cluster(
    RebootDbClusterInput(db_cluster_identifier="my-aurora-cluster")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RebootDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_clusters.with_raw_response.reboot_db_cluster(
    RebootDbClusterInput(db_cluster_identifier="my-aurora-cluster")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RebootDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RebootDbClusterInput](amazon_aurora/models/reboot_db_cluster_input.py) \| [RebootDbClusterInputDict](amazon_aurora/models/reboot_db_cluster_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[RebootDbClusterOutput](amazon_aurora/models/reboot_db_cluster_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[RebootDbClusterOutput](amazon_aurora/models/reboot_db_cluster_output.py)</code> -- DB cluster rebooted successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_db_cluster_from_snapshot(body: RestoreDbClusterFromSnapshotInput | RestoreDbClusterFromSnapshotInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestoreDbClusterFromSnapshotOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new DB cluster from a DB snapshot or DB cluster snapshot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_clusters.with_raw_response.restore_db_cluster_from_snapshot(
    RestoreDbClusterFromSnapshotInput(
        db_cluster_identifier="my-restored-cluster",
        snapshot_identifier="my-cluster-snapshot",
        engine="aurora-postgresql",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestoreDbClusterFromSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_clusters.with_raw_response.restore_db_cluster_from_snapshot(
    RestoreDbClusterFromSnapshotInput(
        db_cluster_identifier="my-restored-cluster",
        snapshot_identifier="my-cluster-snapshot",
        engine="aurora-postgresql",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestoreDbClusterFromSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RestoreDbClusterFromSnapshotInput](amazon_aurora/models/restore_db_cluster_from_snapshot_input.py) \| [RestoreDbClusterFromSnapshotInputDict](amazon_aurora/models/restore_db_cluster_from_snapshot_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[RestoreDbClusterFromSnapshotOutput](amazon_aurora/models/restore_db_cluster_from_snapshot_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestoreDbClusterFromSnapshotOutput](amazon_aurora/models/restore_db_cluster_from_snapshot_output.py)</code> -- DB cluster restore started successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_db_cluster(body: StartDbClusterInput | StartDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDbClusterOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an Amazon Aurora DB cluster that was stopped using the StopDBCluster action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_clusters.with_raw_response.start_db_cluster(
    StartDbClusterInput(db_cluster_identifier="my-aurora-cluster")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_clusters.with_raw_response.start_db_cluster(
    StartDbClusterInput(db_cluster_identifier="my-aurora-cluster")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartDbClusterInput](amazon_aurora/models/start_db_cluster_input.py) \| [StartDbClusterInputDict](amazon_aurora/models/start_db_cluster_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[StartDbClusterOutput](amazon_aurora/models/start_db_cluster_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDbClusterOutput](amazon_aurora/models/start_db_cluster_output.py)</code> -- DB cluster started successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_db_cluster(body: StopDbClusterInput | StopDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopDbClusterOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an Amazon Aurora DB cluster. When you stop a DB cluster, Amazon RDS retains the DB cluster's metadata, including its endpoints and DB parameter groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_clusters.with_raw_response.stop_db_cluster(
    StopDbClusterInput(db_cluster_identifier="my-aurora-cluster")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_clusters.with_raw_response.stop_db_cluster(
    StopDbClusterInput(db_cluster_identifier="my-aurora-cluster")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopDbClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StopDbClusterInput](amazon_aurora/models/stop_db_cluster_input.py) \| [StopDbClusterInputDict](amazon_aurora/models/stop_db_cluster_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[StopDbClusterOutput](amazon_aurora/models/stop_db_cluster_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopDbClusterOutput](amazon_aurora/models/stop_db_cluster_output.py)</code> -- DB cluster stopped successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## DbInstances

> Source: [DbInstances](amazon_aurora/apis/db_instances.py)

<details>
<summary><code>def create_db_instance(body: CreateDbInstanceInput | CreateDbInstanceInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDbInstanceOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new DB instance. DB instances are the compute and memory capacity of an Aurora DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_instances.with_raw_response.create_db_instance(
    CreateDbInstanceInput(
        db_instance_identifier="my-aurora-instance",
        db_instance_class="db.r6g.large",
        engine=Engine.AURORA_POSTGRESQL,
        db_cluster_identifier="my-aurora-cluster",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbInstanceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_instances.with_raw_response.create_db_instance(
    CreateDbInstanceInput(
        db_instance_identifier="my-aurora-instance",
        db_instance_class="db.r6g.large",
        engine=Engine.AURORA_POSTGRESQL,
        db_cluster_identifier="my-aurora-cluster",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDbInstanceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateDbInstanceInput](amazon_aurora/models/create_db_instance_input.py) \| [CreateDbInstanceInputDict](amazon_aurora/models/create_db_instance_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[CreateDbInstanceOutput](amazon_aurora/models/create_db_instance_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDbInstanceOutput](amazon_aurora/models/create_db_instance_output.py)</code> -- DB instance created successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_instance(body: DeleteDbInstanceInput | DeleteDbInstanceInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDbInstanceOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously provisioned DB instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_instances.with_raw_response.delete_db_instance(
    DeleteDbInstanceInput(db_instance_identifier="my-aurora-instance")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDbInstanceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_instances.with_raw_response.delete_db_instance(
    DeleteDbInstanceInput(db_instance_identifier="my-aurora-instance")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDbInstanceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteDbInstanceInput](amazon_aurora/models/delete_db_instance_input.py) \| [DeleteDbInstanceInputDict](amazon_aurora/models/delete_db_instance_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DeleteDbInstanceOutput](amazon_aurora/models/delete_db_instance_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDbInstanceOutput](amazon_aurora/models/delete_db_instance_output.py)</code> -- DB instance deleted successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_instances(body: DescribeDbInstancesInput | DescribeDbInstancesInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDbInstancesOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about provisioned RDS instances associated with Aurora clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_instances.with_raw_response.describe_db_instances(DescribeDbInstancesInput(max_records=20))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbInstancesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.db_instances.with_raw_response.describe_db_instances(
    DescribeDbInstancesInput(max_records=20)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDbInstancesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeDbInstancesInput](amazon_aurora/models/describe_db_instances_input.py) \| [DescribeDbInstancesInputDict](amazon_aurora/models/describe_db_instances_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DescribeDbInstancesOutput](amazon_aurora/models/describe_db_instances_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDbInstancesOutput](amazon_aurora/models/describe_db_instances_output.py)</code> -- DB instances described successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## GlobalClusters

> Source: [GlobalClusters](amazon_aurora/apis/global_clusters.py)

<details>
<summary><code>def create_global_cluster(body: CreateGlobalClusterInput | CreateGlobalClusterInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGlobalClusterOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Aurora global database spread across multiple Amazon Web Services Regions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_clusters.with_raw_response.create_global_cluster(
    CreateGlobalClusterInput(
        global_cluster_identifier="my-global-cluster",
        source_db_cluster_identifier="arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-cluster",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGlobalClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.global_clusters.with_raw_response.create_global_cluster(
    CreateGlobalClusterInput(
        global_cluster_identifier="my-global-cluster",
        source_db_cluster_identifier="arn:aws:rds:us-east-1:123456789012:cluster:my-aurora-cluster",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGlobalClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateGlobalClusterInput](amazon_aurora/models/create_global_cluster_input.py) \| [CreateGlobalClusterInputDict](amazon_aurora/models/create_global_cluster_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[CreateGlobalClusterOutput](amazon_aurora/models/create_global_cluster_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGlobalClusterOutput](amazon_aurora/models/create_global_cluster_output.py)</code> -- Global cluster created successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_global_cluster(body: DeleteGlobalClusterInput | DeleteGlobalClusterInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteGlobalClusterOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a global database cluster. The primary and secondary clusters must already be detached or deleted before attempting to delete a global cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_clusters.with_raw_response.delete_global_cluster(
    DeleteGlobalClusterInput(global_cluster_identifier="my-global-cluster")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteGlobalClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.global_clusters.with_raw_response.delete_global_cluster(
    DeleteGlobalClusterInput(global_cluster_identifier="my-global-cluster")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteGlobalClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteGlobalClusterInput](amazon_aurora/models/delete_global_cluster_input.py) \| [DeleteGlobalClusterInputDict](amazon_aurora/models/delete_global_cluster_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DeleteGlobalClusterOutput](amazon_aurora/models/delete_global_cluster_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteGlobalClusterOutput](amazon_aurora/models/delete_global_cluster_output.py)</code> -- Global cluster deleted successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_global_clusters(body: DescribeGlobalClustersInput | DescribeGlobalClustersInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeGlobalClustersOutput, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about Aurora global database clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_clusters.with_raw_response.describe_global_clusters(DescribeGlobalClustersInput(max_records=20))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeGlobalClustersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.global_clusters.with_raw_response.describe_global_clusters(
    DescribeGlobalClustersInput(max_records=20)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeGlobalClustersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeGlobalClustersInput](amazon_aurora/models/describe_global_clusters_input.py) \| [DescribeGlobalClustersInputDict](amazon_aurora/models/describe_global_clusters_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_aurora/core/results.py)&#91;[DescribeGlobalClustersOutput](amazon_aurora/models/describe_global_clusters_output.py), [RawError](amazon_aurora/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeGlobalClustersOutput](amazon_aurora/models/describe_global_clusters_output.py)</code> -- Global clusters described successfully

**On `Failure`**: `error` is <code>[RawError](amazon_aurora/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

