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
from ..models.create_db_instance_input import CreateDbInstanceInput, CreateDbInstanceInputDict
from ..models.create_db_instance_output import CreateDbInstanceOutput
from ..models.delete_db_instance_input import DeleteDbInstanceInput, DeleteDbInstanceInputDict
from ..models.delete_db_instance_output import DeleteDbInstanceOutput
from ..models.describe_db_instances_input import DescribeDbInstancesInput, DescribeDbInstancesInputDict
from ..models.describe_db_instances_output import DescribeDbInstancesOutput
from ..server.server import Server


class DbInstances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbInstancesWithRawResponse(client, server, auth)

    def create_db_instance(
        self,
        body: CreateDbInstanceInput | CreateDbInstanceInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDbInstanceOutput:
        """Creates a new DB instance. DB instances are the compute and memory capacity of an Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB instance created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_instance(body, request_options=request_options))

    def delete_db_instance(
        self,
        body: DeleteDbInstanceInput | DeleteDbInstanceInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDbInstanceOutput:
        """Deletes a previously provisioned DB instance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB instance deleted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_instance(body, request_options=request_options))

    def describe_db_instances(
        self,
        body: DescribeDbInstancesInput | DescribeDbInstancesInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDbInstancesOutput:
        """Returns information about provisioned RDS instances associated with Aurora clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB instances described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_instances(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbInstancesWithRawResponse:
        return self._with_raw_response


class AsyncDbInstances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbInstancesWithRawResponse(client, server, auth)

    async def create_db_instance(
        self,
        body: CreateDbInstanceInput | CreateDbInstanceInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDbInstanceOutput:
        """Creates a new DB instance. DB instances are the compute and memory capacity of an Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB instance created successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_instance(body, request_options=request_options))

    async def delete_db_instance(
        self,
        body: DeleteDbInstanceInput | DeleteDbInstanceInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDbInstanceOutput:
        """Deletes a previously provisioned DB instance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB instance deleted successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_instance(body, request_options=request_options))

    async def describe_db_instances(
        self,
        body: DescribeDbInstancesInput | DescribeDbInstancesInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDbInstancesOutput:
        """Returns information about provisioned RDS instances associated with Aurora clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            DB instances described successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_db_instances(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDbInstancesWithRawResponse:
        return self._with_raw_response


class DbInstancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_instance(
        self,
        body: CreateDbInstanceInput | CreateDbInstanceInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbInstanceOutput, RawError]:
        """Creates a new DB instance. DB instances are the compute and memory capacity of an Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbInstanceInput | CreateDbInstanceInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDbInstanceOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_db_instance(
        self,
        body: DeleteDbInstanceInput | DeleteDbInstanceInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDbInstanceOutput, RawError]:
        """Deletes a previously provisioned DB instance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteDbInstanceInput | DeleteDbInstanceInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDbInstanceOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_db_instances(
        self,
        body: DescribeDbInstancesInput | DescribeDbInstancesInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbInstancesOutput, RawError]:
        """Returns information about provisioned RDS instances associated with Aurora clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbInstancesInput | DescribeDbInstancesInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDbInstancesOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDbInstancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_instance(
        self,
        body: CreateDbInstanceInput | CreateDbInstanceInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDbInstanceOutput, RawError]:
        """Creates a new DB instance. DB instances are the compute and memory capacity of an Aurora DB cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDbInstanceInput | CreateDbInstanceInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDbInstanceOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_db_instance(
        self,
        body: DeleteDbInstanceInput | DeleteDbInstanceInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDbInstanceOutput, RawError]:
        """Deletes a previously provisioned DB instance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteDbInstanceInput | DeleteDbInstanceInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDbInstanceOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_db_instances(
        self,
        body: DescribeDbInstancesInput | DescribeDbInstancesInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDbInstancesOutput, RawError]:
        """Returns information about provisioned RDS instances associated with Aurora clusters.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeDbInstancesInput | DescribeDbInstancesInputDict](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDbInstancesOutput],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
