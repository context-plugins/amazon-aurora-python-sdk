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
from ..models.create_db_cluster_snapshot_input import CreateDbClusterSnapshotInput, CreateDbClusterSnapshotInputDict
from ..models.create_db_cluster_snapshot_output import CreateDbClusterSnapshotOutput
from ..models.delete_db_cluster_snapshot_input import DeleteDbClusterSnapshotInput, DeleteDbClusterSnapshotInputDict
from ..models.delete_db_cluster_snapshot_output import DeleteDbClusterSnapshotOutput
from ..models.describe_db_cluster_snapshots_input import (
    DescribeDbClusterSnapshotsInput,
    DescribeDbClusterSnapshotsInputDict,
)
from ..models.describe_db_cluster_snapshots_output import DescribeDbClusterSnapshotsOutput
from ..server.server import Server


class DbClusterSnapshots:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbClusterSnapshotsWithRawResponse(client, server, auth)

    def create_db_cluster_snapshot(
        self,
        body: CreateDbClusterSnapshotInput | CreateDbClusterSnapshotInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDbClusterSnapshotOutput:
        """Creates a snapshot of a DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster snapshot created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_cluster_snapshot(body, request_options=request_options))

    def delete_db_cluster_snapshot(
        self,
        body: DeleteDbClusterSnapshotInput | DeleteDbClusterSnapshotInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDbClusterSnapshotOutput:
        """Deletes a DB cluster snapshot. If the snapshot is being copied, the copy operation is terminated.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster snapshot deleted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_cluster_snapshot(body, request_options=request_options))

    def describe_db_cluster_snapshots(
        self,
        body: DescribeDbClusterSnapshotsInput | DescribeDbClusterSnapshotsInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDbClusterSnapshotsOutput:
        """Returns information about DB cluster snapshots.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster snapshots described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_cluster_snapshots(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbClusterSnapshotsWithRawResponse:
        return self._with_raw_response


class AsyncDbClusterSnapshots:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbClusterSnapshotsWithRawResponse(client, server, auth)

    async def create_db_cluster_snapshot(
        self,
        body: CreateDbClusterSnapshotInput | CreateDbClusterSnapshotInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDbClusterSnapshotOutput:
        """Creates a snapshot of a DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster snapshot created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_cluster_snapshot(body, request_options=request_options))

    async def delete_db_cluster_snapshot(
        self,
        body: DeleteDbClusterSnapshotInput | DeleteDbClusterSnapshotInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDbClusterSnapshotOutput:
        """Deletes a DB cluster snapshot. If the snapshot is being copied, the copy operation is terminated.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster snapshot deleted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_cluster_snapshot(body, request_options=request_options))

    async def describe_db_cluster_snapshots(
        self,
        body: DescribeDbClusterSnapshotsInput | DescribeDbClusterSnapshotsInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDbClusterSnapshotsOutput:
        """Returns information about DB cluster snapshots.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster snapshots described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_snapshots(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDbClusterSnapshotsWithRawResponse:
        return self._with_raw_response


class DbClusterSnapshotsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster_snapshot(
        self,
        body: CreateDbClusterSnapshotInput | CreateDbClusterSnapshotInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbClusterSnapshotOutput, RawError]:
        """Creates a snapshot of a DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbClusterSnapshotInput | CreateDbClusterSnapshotInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDbClusterSnapshotOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_db_cluster_snapshot(
        self,
        body: DeleteDbClusterSnapshotInput | DeleteDbClusterSnapshotInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDbClusterSnapshotOutput, RawError]:
        """Deletes a DB cluster snapshot. If the snapshot is being copied, the copy operation is terminated.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteDbClusterSnapshotInput | DeleteDbClusterSnapshotInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDbClusterSnapshotOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_db_cluster_snapshots(
        self,
        body: DescribeDbClusterSnapshotsInput | DescribeDbClusterSnapshotsInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbClusterSnapshotsOutput, RawError]:
        """Returns information about DB cluster snapshots.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbClusterSnapshotsInput | DescribeDbClusterSnapshotsInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDbClusterSnapshotsOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDbClusterSnapshotsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster_snapshot(
        self,
        body: CreateDbClusterSnapshotInput | CreateDbClusterSnapshotInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbClusterSnapshotOutput, RawError]:
        """Creates a snapshot of a DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbClusterSnapshotInput | CreateDbClusterSnapshotInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDbClusterSnapshotOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_db_cluster_snapshot(
        self,
        body: DeleteDbClusterSnapshotInput | DeleteDbClusterSnapshotInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDbClusterSnapshotOutput, RawError]:
        """Deletes a DB cluster snapshot. If the snapshot is being copied, the copy operation is terminated.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteDbClusterSnapshotInput | DeleteDbClusterSnapshotInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDbClusterSnapshotOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_db_cluster_snapshots(
        self,
        body: DescribeDbClusterSnapshotsInput | DescribeDbClusterSnapshotsInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbClusterSnapshotsOutput, RawError]:
        """Returns information about DB cluster snapshots.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbClusterSnapshotsInput | DescribeDbClusterSnapshotsInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDbClusterSnapshotsOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
