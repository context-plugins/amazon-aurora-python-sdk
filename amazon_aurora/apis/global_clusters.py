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
from ..models.create_global_cluster_input import CreateGlobalClusterInput, CreateGlobalClusterInputDict
from ..models.create_global_cluster_output import CreateGlobalClusterOutput
from ..models.delete_global_cluster_input import DeleteGlobalClusterInput, DeleteGlobalClusterInputDict
from ..models.delete_global_cluster_output import DeleteGlobalClusterOutput
from ..models.describe_global_clusters_input import DescribeGlobalClustersInput, DescribeGlobalClustersInputDict
from ..models.describe_global_clusters_output import DescribeGlobalClustersOutput
from ..server.server import Server


class GlobalClusters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GlobalClustersWithRawResponse(client, server, auth)

    def create_global_cluster(
        self,
        body: CreateGlobalClusterInput | CreateGlobalClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGlobalClusterOutput:
        """Creates an Aurora global database spread across multiple Amazon Web Services Regions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Global cluster created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_global_cluster(body, request_options=request_options))

    def delete_global_cluster(
        self,
        body: DeleteGlobalClusterInput | DeleteGlobalClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteGlobalClusterOutput:
        """Deletes a global database cluster. The primary and secondary clusters must already be detached or deleted
        before attempting to delete a global cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Global cluster deleted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_global_cluster(body, request_options=request_options))

    def describe_global_clusters(
        self,
        body: DescribeGlobalClustersInput | DescribeGlobalClustersInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeGlobalClustersOutput:
        """Returns information about Aurora global database clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Global clusters described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_global_clusters(body, request_options=request_options))

    @property
    def with_raw_response(self) -> GlobalClustersWithRawResponse:
        return self._with_raw_response


class AsyncGlobalClusters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGlobalClustersWithRawResponse(client, server, auth)

    async def create_global_cluster(
        self,
        body: CreateGlobalClusterInput | CreateGlobalClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGlobalClusterOutput:
        """Creates an Aurora global database spread across multiple Amazon Web Services Regions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Global cluster created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_global_cluster(body, request_options=request_options))

    async def delete_global_cluster(
        self,
        body: DeleteGlobalClusterInput | DeleteGlobalClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteGlobalClusterOutput:
        """Deletes a global database cluster. The primary and secondary clusters must already be detached or deleted
        before attempting to delete a global cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Global cluster deleted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_global_cluster(body, request_options=request_options))

    async def describe_global_clusters(
        self,
        body: DescribeGlobalClustersInput | DescribeGlobalClustersInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeGlobalClustersOutput:
        """Returns information about Aurora global database clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Global clusters described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_global_clusters(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGlobalClustersWithRawResponse:
        return self._with_raw_response


class GlobalClustersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_global_cluster(
        self,
        body: CreateGlobalClusterInput | CreateGlobalClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGlobalClusterOutput, RawError]:
        """Creates an Aurora global database spread across multiple Amazon Web Services Regions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateGlobalClusterInput | CreateGlobalClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGlobalClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_global_cluster(
        self,
        body: DeleteGlobalClusterInput | DeleteGlobalClusterInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteGlobalClusterOutput, RawError]:
        """Deletes a global database cluster. The primary and secondary clusters must already be detached or deleted
        before attempting to delete a global cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteGlobalClusterInput | DeleteGlobalClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteGlobalClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_global_clusters(
        self,
        body: DescribeGlobalClustersInput | DescribeGlobalClustersInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeGlobalClustersOutput, RawError]:
        """Returns information about Aurora global database clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeGlobalClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeGlobalClustersInput | DescribeGlobalClustersInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeGlobalClustersOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncGlobalClustersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_global_cluster(
        self,
        body: CreateGlobalClusterInput | CreateGlobalClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGlobalClusterOutput, RawError]:
        """Creates an Aurora global database spread across multiple Amazon Web Services Regions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateGlobalClusterInput | CreateGlobalClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGlobalClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_global_cluster(
        self,
        body: DeleteGlobalClusterInput | DeleteGlobalClusterInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteGlobalClusterOutput, RawError]:
        """Deletes a global database cluster. The primary and secondary clusters must already be detached or deleted
        before attempting to delete a global cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteGlobalClusterInput | DeleteGlobalClusterInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteGlobalClusterOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_global_clusters(
        self,
        body: DescribeGlobalClustersInput | DescribeGlobalClustersInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeGlobalClustersOutput, RawError]:
        """Returns information about Aurora global database clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeGlobalClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeGlobalClustersInput | DescribeGlobalClustersInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeGlobalClustersOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
