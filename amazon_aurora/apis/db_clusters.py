from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.create_db_cluster_input import CreateDbClusterInput, CreateDbClusterInputDict
from ..models.create_db_cluster_output import CreateDbClusterOutput
from ..models.delete_db_cluster_input import DeleteDbClusterInput, DeleteDbClusterInputDict
from ..models.delete_db_cluster_output import DeleteDbClusterOutput
from ..models.describe_db_clusters_input import DescribeDbClustersInput, DescribeDbClustersInputDict
from ..models.describe_db_clusters_output import DescribeDbClustersOutput
from ..models.modify_db_cluster_input import ModifyDbClusterInput, ModifyDbClusterInputDict
from ..models.modify_db_cluster_output import ModifyDbClusterOutput
from ..models.reboot_db_cluster_input import RebootDbClusterInput, RebootDbClusterInputDict
from ..models.reboot_db_cluster_output import RebootDbClusterOutput
from ..models.restore_db_cluster_from_snapshot_input import (
    RestoreDbClusterFromSnapshotInput,
    RestoreDbClusterFromSnapshotInputDict,
)
from ..models.restore_db_cluster_from_snapshot_output import RestoreDbClusterFromSnapshotOutput
from ..models.start_db_cluster_input import StartDbClusterInput, StartDbClusterInputDict
from ..models.start_db_cluster_output import StartDbClusterOutput
from ..models.stop_db_cluster_input import StopDbClusterInput, StopDbClusterInputDict
from ..models.stop_db_cluster_output import StopDbClusterOutput
from ..server.server import Server


class DbClusters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbClustersWithRawResponse(client, server, auth)

    def create_db_cluster(
        self,
        body: CreateDbClusterInput | CreateDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDbClusterOutput:
        """Creates a new Amazon Aurora DB cluster. You can use the ReplicationSourceIdentifier parameter to create an
        Amazon Aurora DB cluster as a read replica of another DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_cluster(body, request_options=request_options))

    def delete_db_cluster(
        self,
        body: DeleteDbClusterInput | DeleteDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDbClusterOutput:
        """Deletes a previously provisioned DB cluster. When you delete a DB cluster, all automated backups for that DB
        cluster are deleted and can't be recovered.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster deleted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_cluster(body, request_options=request_options))

    def describe_db_clusters(
        self,
        body: DescribeDbClustersInput | DescribeDbClustersInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDbClustersOutput:
        """Returns information about provisioned Amazon Aurora DB clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB clusters described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_clusters(body, request_options=request_options))

    def modify_db_cluster(
        self,
        body: ModifyDbClusterInput | ModifyDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ModifyDbClusterOutput:
        """Modifies settings for a DB cluster. You can change one or more database configuration parameters by
        specifying these parameters and the new values in the request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster modified successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_db_cluster(body, request_options=request_options))

    def reboot_db_cluster(
        self,
        body: RebootDbClusterInput | RebootDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RebootDbClusterOutput:
        """Reboots an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster rebooted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reboot_db_cluster(body, request_options=request_options))

    def restore_db_cluster_from_snapshot(
        self,
        body: RestoreDbClusterFromSnapshotInput | RestoreDbClusterFromSnapshotInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RestoreDbClusterFromSnapshotOutput:
        """Creates a new DB cluster from a DB snapshot or DB cluster snapshot.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster restore started successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.restore_db_cluster_from_snapshot(body, request_options=request_options))

    def start_db_cluster(
        self,
        body: StartDbClusterInput | StartDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDbClusterOutput:
        """Starts an Amazon Aurora DB cluster that was stopped using the StopDBCluster action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster started successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_db_cluster(body, request_options=request_options))

    def stop_db_cluster(
        self, body: StopDbClusterInput | StopDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopDbClusterOutput:
        """Stops an Amazon Aurora DB cluster. When you stop a DB cluster, Amazon RDS retains the DB cluster's metadata,
        including its endpoints and DB parameter groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster stopped successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_db_cluster(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbClustersWithRawResponse:
        return self._with_raw_response


class AsyncDbClusters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbClustersWithRawResponse(client, server, auth)

    async def create_db_cluster(
        self,
        body: CreateDbClusterInput | CreateDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDbClusterOutput:
        """Creates a new Amazon Aurora DB cluster. You can use the ReplicationSourceIdentifier parameter to create an
        Amazon Aurora DB cluster as a read replica of another DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_cluster(body, request_options=request_options))

    async def delete_db_cluster(
        self,
        body: DeleteDbClusterInput | DeleteDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDbClusterOutput:
        """Deletes a previously provisioned DB cluster. When you delete a DB cluster, all automated backups for that DB
        cluster are deleted and can't be recovered.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster deleted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_cluster(body, request_options=request_options))

    async def describe_db_clusters(
        self,
        body: DescribeDbClustersInput | DescribeDbClustersInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDbClustersOutput:
        """Returns information about provisioned Amazon Aurora DB clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB clusters described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_db_clusters(body, request_options=request_options))

    async def modify_db_cluster(
        self,
        body: ModifyDbClusterInput | ModifyDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ModifyDbClusterOutput:
        """Modifies settings for a DB cluster. You can change one or more database configuration parameters by
        specifying these parameters and the new values in the request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster modified successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_db_cluster(body, request_options=request_options))

    async def reboot_db_cluster(
        self,
        body: RebootDbClusterInput | RebootDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RebootDbClusterOutput:
        """Reboots an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster rebooted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reboot_db_cluster(body, request_options=request_options))

    async def restore_db_cluster_from_snapshot(
        self,
        body: RestoreDbClusterFromSnapshotInput | RestoreDbClusterFromSnapshotInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RestoreDbClusterFromSnapshotOutput:
        """Creates a new DB cluster from a DB snapshot or DB cluster snapshot.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster restore started successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_db_cluster_from_snapshot(body, request_options=request_options)
        )

    async def start_db_cluster(
        self,
        body: StartDbClusterInput | StartDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDbClusterOutput:
        """Starts an Amazon Aurora DB cluster that was stopped using the StopDBCluster action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster started successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_db_cluster(body, request_options=request_options))

    async def stop_db_cluster(
        self,
        body: StopDbClusterInput | StopDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopDbClusterOutput:
        """Stops an Amazon Aurora DB cluster. When you stop a DB cluster, Amazon RDS retains the DB cluster's metadata,
        including its endpoints and DB parameter groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster stopped successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_db_cluster(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDbClustersWithRawResponse:
        return self._with_raw_response


class DbClustersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster(
        self,
        body: CreateDbClusterInput | CreateDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbClusterOutput, RawError]:
        """Creates a new Amazon Aurora DB cluster. You can use the ReplicationSourceIdentifier parameter to create an
        Amazon Aurora DB cluster as a read replica of another DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbClusterInput | CreateDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_db_cluster(
        self,
        body: DeleteDbClusterInput | DeleteDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDbClusterOutput, RawError]:
        """Deletes a previously provisioned DB cluster. When you delete a DB cluster, all automated backups for that DB
        cluster are deleted and can't be recovered.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteDbClusterInput | DeleteDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_db_clusters(
        self,
        body: DescribeDbClustersInput | DescribeDbClustersInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbClustersOutput, RawError]:
        """Returns information about provisioned Amazon Aurora DB clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbClustersInput | DescribeDbClustersInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDbClustersOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_db_cluster(
        self,
        body: ModifyDbClusterInput | ModifyDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ModifyDbClusterOutput, RawError]:
        """Modifies settings for a DB cluster. You can change one or more database configuration parameters by
        specifying these parameters and the new values in the request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModifyDbClusterInput | ModifyDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ModifyDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reboot_db_cluster(
        self,
        body: RebootDbClusterInput | RebootDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RebootDbClusterOutput, RawError]:
        """Reboots an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RebootDbClusterInput | RebootDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RebootDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def restore_db_cluster_from_snapshot(
        self,
        body: RestoreDbClusterFromSnapshotInput | RestoreDbClusterFromSnapshotInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RestoreDbClusterFromSnapshotOutput, RawError]:
        """Creates a new DB cluster from a DB snapshot or DB cluster snapshot.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreDBClusterFromSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestoreDbClusterFromSnapshotInput | RestoreDbClusterFromSnapshotInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestoreDbClusterFromSnapshotOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def start_db_cluster(
        self,
        body: StartDbClusterInput | StartDbClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDbClusterOutput, RawError]:
        """Starts an Amazon Aurora DB cluster that was stopped using the StopDBCluster action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartDbClusterInput | StartDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def stop_db_cluster(
        self, body: StopDbClusterInput | StopDbClusterInputDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopDbClusterOutput, RawError]:
        """Stops an Amazon Aurora DB cluster. When you stop a DB cluster, Amazon RDS retains the DB cluster's metadata,
        including its endpoints and DB parameter groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopDbClusterInput | StopDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDbClustersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster(
        self,
        body: CreateDbClusterInput | CreateDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbClusterOutput, RawError]:
        """Creates a new Amazon Aurora DB cluster. You can use the ReplicationSourceIdentifier parameter to create an
        Amazon Aurora DB cluster as a read replica of another DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbClusterInput | CreateDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_db_cluster(
        self,
        body: DeleteDbClusterInput | DeleteDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDbClusterOutput, RawError]:
        """Deletes a previously provisioned DB cluster. When you delete a DB cluster, all automated backups for that DB
        cluster are deleted and can't be recovered.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteDbClusterInput | DeleteDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_db_clusters(
        self,
        body: DescribeDbClustersInput | DescribeDbClustersInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbClustersOutput, RawError]:
        """Returns information about provisioned Amazon Aurora DB clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbClustersInput | DescribeDbClustersInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDbClustersOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_db_cluster(
        self,
        body: ModifyDbClusterInput | ModifyDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ModifyDbClusterOutput, RawError]:
        """Modifies settings for a DB cluster. You can change one or more database configuration parameters by
        specifying these parameters and the new values in the request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModifyDbClusterInput | ModifyDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ModifyDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reboot_db_cluster(
        self,
        body: RebootDbClusterInput | RebootDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RebootDbClusterOutput, RawError]:
        """Reboots an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RebootDbClusterInput | RebootDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RebootDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def restore_db_cluster_from_snapshot(
        self,
        body: RestoreDbClusterFromSnapshotInput | RestoreDbClusterFromSnapshotInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RestoreDbClusterFromSnapshotOutput, RawError]:
        """Creates a new DB cluster from a DB snapshot or DB cluster snapshot.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreDBClusterFromSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestoreDbClusterFromSnapshotInput | RestoreDbClusterFromSnapshotInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestoreDbClusterFromSnapshotOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def start_db_cluster(
        self,
        body: StartDbClusterInput | StartDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDbClusterOutput, RawError]:
        """Starts an Amazon Aurora DB cluster that was stopped using the StopDBCluster action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartDbClusterInput | StartDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def stop_db_cluster(
        self,
        body: StopDbClusterInput | StopDbClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopDbClusterOutput, RawError]:
        """Stops an Amazon Aurora DB cluster. When you stop a DB cluster, Amazon RDS retains the DB cluster's metadata,
        including its endpoints and DB parameter groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopDbClusterInput | StopDbClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopDbClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
