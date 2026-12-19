from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_availability_job_response_200 import GetAvailabilityJobResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    property_id: int,
    job_id: str,
    *,
    vrbo_listing_number: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["vrboListingNumber"] = vrbo_listing_number


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/availability/{property_id}/jobs/{job_id}".format(property_id=quote(str(property_id), safe=""),job_id=quote(str(job_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetAvailabilityJobResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAvailabilityJobResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetAvailabilityJobResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    property_id: int,
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
    vrbo_listing_number: str | Unset = UNSET,

) -> Response[Error | GetAvailabilityJobResponse200]:
    r""" Get a channel calendar write job

     The status of a write `PUT /v1/availability/{propertyId}` with `channels: [\"vrbo\"]` queued — the
    URL is its `Location` header. Vrbo takes calendar writes at a pace of its own: `queued`, then
    `done`, `partial` (some nights not written; `stats` says which and why) or `failed`. Same answer as
    `GET /v1/channels/vrbo/listings/{id}/availability?jobId=`.

    Args:
        property_id (int):
        job_id (str):
        vrbo_listing_number (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAvailabilityJobResponse200]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
job_id=job_id,
vrbo_listing_number=vrbo_listing_number,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    property_id: int,
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
    vrbo_listing_number: str | Unset = UNSET,

) -> Error | GetAvailabilityJobResponse200 | None:
    r""" Get a channel calendar write job

     The status of a write `PUT /v1/availability/{propertyId}` with `channels: [\"vrbo\"]` queued — the
    URL is its `Location` header. Vrbo takes calendar writes at a pace of its own: `queued`, then
    `done`, `partial` (some nights not written; `stats` says which and why) or `failed`. Same answer as
    `GET /v1/channels/vrbo/listings/{id}/availability?jobId=`.

    Args:
        property_id (int):
        job_id (str):
        vrbo_listing_number (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAvailabilityJobResponse200
     """


    return sync_detailed(
        property_id=property_id,
job_id=job_id,
client=client,
vrbo_listing_number=vrbo_listing_number,

    ).parsed

async def asyncio_detailed(
    property_id: int,
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
    vrbo_listing_number: str | Unset = UNSET,

) -> Response[Error | GetAvailabilityJobResponse200]:
    r""" Get a channel calendar write job

     The status of a write `PUT /v1/availability/{propertyId}` with `channels: [\"vrbo\"]` queued — the
    URL is its `Location` header. Vrbo takes calendar writes at a pace of its own: `queued`, then
    `done`, `partial` (some nights not written; `stats` says which and why) or `failed`. Same answer as
    `GET /v1/channels/vrbo/listings/{id}/availability?jobId=`.

    Args:
        property_id (int):
        job_id (str):
        vrbo_listing_number (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAvailabilityJobResponse200]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
job_id=job_id,
vrbo_listing_number=vrbo_listing_number,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    property_id: int,
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
    vrbo_listing_number: str | Unset = UNSET,

) -> Error | GetAvailabilityJobResponse200 | None:
    r""" Get a channel calendar write job

     The status of a write `PUT /v1/availability/{propertyId}` with `channels: [\"vrbo\"]` queued — the
    URL is its `Location` header. Vrbo takes calendar writes at a pace of its own: `queued`, then
    `done`, `partial` (some nights not written; `stats` says which and why) or `failed`. Same answer as
    `GET /v1/channels/vrbo/listings/{id}/availability?jobId=`.

    Args:
        property_id (int):
        job_id (str):
        vrbo_listing_number (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAvailabilityJobResponse200
     """


    return (await asyncio_detailed(
        property_id=property_id,
job_id=job_id,
client=client,
vrbo_listing_number=vrbo_listing_number,

    )).parsed
