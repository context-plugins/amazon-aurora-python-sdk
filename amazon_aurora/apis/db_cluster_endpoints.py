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
from ..models.create_db_cluster_endpoint_input import CreateDbClusterEndpointInput, CreateDbClusterEndpointInputDict
from ..models.create_db_cluster_endpoint_output import CreateDbClusterEndpointOutput
from ..models.describe_db_cluster_endpoints_input import (
    DescribeDbClusterEndpointsInput,
    DescribeDbClusterEndpointsInputDict,
)
from ..models.describe_db_cluster_endpoints_output import DescribeDbClusterEndpointsOutput
from ..server.server import Server


class DbClusterEndpoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbClusterEndpointsWithRawResponse(client, server, auth)

    def create_db_cluster_endpoint(
        self,
        body: CreateDbClusterEndpointInput | CreateDbClusterEndpointInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDbClusterEndpointOutput:
        """Creates a new custom endpoint and associates it with an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster endpoint created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_cluster_endpoint(body, request_options=request_options))

    def describe_db_cluster_endpoints(
        self,
        body: DescribeDbClusterEndpointsInput | DescribeDbClusterEndpointsInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDbClusterEndpointsOutput:
        """Returns information about endpoints for an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster endpoints described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_cluster_endpoints(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbClusterEndpointsWithRawResponse:
        return self._with_raw_response


class AsyncDbClusterEndpoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbClusterEndpointsWithRawResponse(client, server, auth)

    async def create_db_cluster_endpoint(
        self,
        body: CreateDbClusterEndpointInput | CreateDbClusterEndpointInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDbClusterEndpointOutput:
        """Creates a new custom endpoint and associates it with an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster endpoint created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_cluster_endpoint(body, request_options=request_options))

    async def describe_db_cluster_endpoints(
        self,
        body: DescribeDbClusterEndpointsInput | DescribeDbClusterEndpointsInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDbClusterEndpointsOutput:
        """Returns information about endpoints for an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster endpoints described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_endpoints(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDbClusterEndpointsWithRawResponse:
        return self._with_raw_response


class DbClusterEndpointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster_endpoint(
        self,
        body: CreateDbClusterEndpointInput | CreateDbClusterEndpointInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbClusterEndpointOutput, RawError]:
        """Creates a new custom endpoint and associates it with an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbClusterEndpointInput | CreateDbClusterEndpointInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDbClusterEndpointOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_db_cluster_endpoints(
        self,
        body: DescribeDbClusterEndpointsInput | DescribeDbClusterEndpointsInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbClusterEndpointsOutput, RawError]:
        """Returns information about endpoints for an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbClusterEndpointsInput | DescribeDbClusterEndpointsInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDbClusterEndpointsOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDbClusterEndpointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster_endpoint(
        self,
        body: CreateDbClusterEndpointInput | CreateDbClusterEndpointInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbClusterEndpointOutput, RawError]:
        """Creates a new custom endpoint and associates it with an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbClusterEndpointInput | CreateDbClusterEndpointInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDbClusterEndpointOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_db_cluster_endpoints(
        self,
        body: DescribeDbClusterEndpointsInput | DescribeDbClusterEndpointsInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbClusterEndpointsOutput, RawError]:
        """Returns information about endpoints for an Amazon Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbClusterEndpointsInput | DescribeDbClusterEndpointsInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDbClusterEndpointsOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
