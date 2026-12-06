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
from ..models.create_db_cluster_parameter_group_input import (
    CreateDbClusterParameterGroupInput,
    CreateDbClusterParameterGroupInputDict,
)
from ..models.create_db_cluster_parameter_group_output import CreateDbClusterParameterGroupOutput
from ..models.describe_db_cluster_parameter_groups_input import (
    DescribeDbClusterParameterGroupsInput,
    DescribeDbClusterParameterGroupsInputDict,
)
from ..models.describe_db_cluster_parameter_groups_output import DescribeDbClusterParameterGroupsOutput
from ..server.server import Server


class DbClusterParameterGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbClusterParameterGroupsWithRawResponse(client, server, auth)

    def create_db_cluster_parameter_group(
        self,
        body: CreateDbClusterParameterGroupInput | CreateDbClusterParameterGroupInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDbClusterParameterGroupOutput:
        """Creates a new DB cluster parameter group. Parameters in a DB cluster parameter group apply to all of the
        instances in a DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster parameter group created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_cluster_parameter_group(body, request_options=request_options))

    def describe_db_cluster_parameter_groups(
        self,
        body: DescribeDbClusterParameterGroupsInput | DescribeDbClusterParameterGroupsInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDbClusterParameterGroupsOutput:
        """Returns a list of DBClusterParameterGroup descriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster parameter groups described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_db_cluster_parameter_groups(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DbClusterParameterGroupsWithRawResponse:
        return self._with_raw_response


class AsyncDbClusterParameterGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbClusterParameterGroupsWithRawResponse(client, server, auth)

    async def create_db_cluster_parameter_group(
        self,
        body: CreateDbClusterParameterGroupInput | CreateDbClusterParameterGroupInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDbClusterParameterGroupOutput:
        """Creates a new DB cluster parameter group. Parameters in a DB cluster parameter group apply to all of the
        instances in a DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster parameter group created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_db_cluster_parameter_group(body, request_options=request_options)
        )

    async def describe_db_cluster_parameter_groups(
        self,
        body: DescribeDbClusterParameterGroupsInput | DescribeDbClusterParameterGroupsInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDbClusterParameterGroupsOutput:
        """Returns a list of DBClusterParameterGroup descriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB cluster parameter groups described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_parameter_groups(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDbClusterParameterGroupsWithRawResponse:
        return self._with_raw_response


class DbClusterParameterGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster_parameter_group(
        self,
        body: CreateDbClusterParameterGroupInput | CreateDbClusterParameterGroupInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbClusterParameterGroupOutput, RawError]:
        """Creates a new DB cluster parameter group. Parameters in a DB cluster parameter group apply to all of the
        instances in a DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbClusterParameterGroupInput | CreateDbClusterParameterGroupInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDbClusterParameterGroupOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_db_cluster_parameter_groups(
        self,
        body: DescribeDbClusterParameterGroupsInput | DescribeDbClusterParameterGroupsInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbClusterParameterGroupsOutput, RawError]:
        """Returns a list of DBClusterParameterGroup descriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterParameterGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbClusterParameterGroupsInput | DescribeDbClusterParameterGroupsInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDbClusterParameterGroupsOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDbClusterParameterGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster_parameter_group(
        self,
        body: CreateDbClusterParameterGroupInput | CreateDbClusterParameterGroupInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbClusterParameterGroupOutput, RawError]:
        """Creates a new DB cluster parameter group. Parameters in a DB cluster parameter group apply to all of the
        instances in a DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbClusterParameterGroupInput | CreateDbClusterParameterGroupInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDbClusterParameterGroupOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_db_cluster_parameter_groups(
        self,
        body: DescribeDbClusterParameterGroupsInput | DescribeDbClusterParameterGroupsInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbClusterParameterGroupsOutput, RawError]:
        """Returns a list of DBClusterParameterGroup descriptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterParameterGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbClusterParameterGroupsInput | DescribeDbClusterParameterGroupsInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDbClusterParameterGroupsOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
