from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.expedia_create_property_request import ExpediaCreatePropertyRequest
from ...models.expedia_job_accepted import ExpediaJobAccepted
from typing import cast



def _get_kwargs(
    *,
    body: ExpediaCreatePropertyRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/expedia/properties",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ExpediaJobAccepted | None:
    if response.status_code == 202:
        response_202 = ExpediaJobAccepted.from_dict(response.json())



        return response_202

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ExpediaJobAccepted]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ExpediaCreatePropertyRequest,

) -> Response[Error | ExpediaJobAccepted]:
    """ Create an Expedia property

     Creates the property in Expedia Partner Central and submits it for Expedia's review (usually 2–3
    business days): address, room types with their unit counts and base rates, photos, policies, taxes,
    compliance and the contract, in one call.

    Expedia Partner Central lists properties with **2 or more units** — a single home is listed through
    Vrbo. Each unit later maps to one of your listings (`POST /v1/connections/{id}/mappings`), and rates
    & availability then follow those listings' calendars.

    Async: returns a `jobId`; the job's `result.propertyId` is the new property. Inventory stays closed
    until you turn on sync, so nothing sells before it is mapped.

    Args:
        body (ExpediaCreatePropertyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExpediaJobAccepted]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ExpediaCreatePropertyRequest,

) -> Error | ExpediaJobAccepted | None:
    """ Create an Expedia property

     Creates the property in Expedia Partner Central and submits it for Expedia's review (usually 2–3
    business days): address, room types with their unit counts and base rates, photos, policies, taxes,
    compliance and the contract, in one call.

    Expedia Partner Central lists properties with **2 or more units** — a single home is listed through
    Vrbo. Each unit later maps to one of your listings (`POST /v1/connections/{id}/mappings`), and rates
    & availability then follow those listings' calendars.

    Async: returns a `jobId`; the job's `result.propertyId` is the new property. Inventory stays closed
    until you turn on sync, so nothing sells before it is mapped.

    Args:
        body (ExpediaCreatePropertyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExpediaJobAccepted
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ExpediaCreatePropertyRequest,

) -> Response[Error | ExpediaJobAccepted]:
    """ Create an Expedia property

     Creates the property in Expedia Partner Central and submits it for Expedia's review (usually 2–3
    business days): address, room types with their unit counts and base rates, photos, policies, taxes,
    compliance and the contract, in one call.

    Expedia Partner Central lists properties with **2 or more units** — a single home is listed through
    Vrbo. Each unit later maps to one of your listings (`POST /v1/connections/{id}/mappings`), and rates
    & availability then follow those listings' calendars.

    Async: returns a `jobId`; the job's `result.propertyId` is the new property. Inventory stays closed
    until you turn on sync, so nothing sells before it is mapped.

    Args:
        body (ExpediaCreatePropertyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExpediaJobAccepted]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ExpediaCreatePropertyRequest,

) -> Error | ExpediaJobAccepted | None:
    """ Create an Expedia property

     Creates the property in Expedia Partner Central and submits it for Expedia's review (usually 2–3
    business days): address, room types with their unit counts and base rates, photos, policies, taxes,
    compliance and the contract, in one call.

    Expedia Partner Central lists properties with **2 or more units** — a single home is listed through
    Vrbo. Each unit later maps to one of your listings (`POST /v1/connections/{id}/mappings`), and rates
    & availability then follow those listings' calendars.

    Async: returns a `jobId`; the job's `result.propertyId` is the new property. Inventory stays closed
    until you turn on sync, so nothing sells before it is mapped.

    Args:
        body (ExpediaCreatePropertyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExpediaJobAccepted
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
