from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_listing_quality_response_200 import GetListingQualityResponse200
from ...models.get_listing_quality_type import GetListingQualityType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    hotel_id: str | Unset = UNSET,
    type_: GetListingQualityType | Unset = GetListingQualityType.ALL,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/quality".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetListingQualityResponse200 | None:
    if response.status_code == 200:
        response_200 = GetListingQualityResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetListingQualityResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    hotel_id: str | Unset = UNSET,
    type_: GetListingQualityType | Unset = GetListingQualityType.ALL,
    wait: bool | Unset = UNSET,

) -> Response[Error | GetListingQualityResponse200]:
    r""" Get a listing's quality on every channel

     The listing's quality on each channel it is connected to — Airbnb, Booking.com and Expedia — in one
    call. Each channel's entry is exactly what that channel's own quality route answers (`GET
    /v1/channels/airbnb/listings/{id}/quality`, `GET /v1/channels/booking/listings/{id}/quality`, `GET
    /v1/channels/expedia/listings/{id}/quality`), with a `status`.

    A channel the listing is connected to is never left out: when it cannot be read its entry is
    `status: \"unavailable\"` with the channel's error (code, message, fix) and the HTTP status it
    answered with. Expedia's read is a Partner Central job: when it is still running its entry is
    `status: \"pending\"` with `jobId` and `poll` (`?wait=false` queues it and answers at once).
    Channels the listing is not on are listed in `notConnected`. Vrbo has no quality read.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):
        hotel_id (str | Unset):
        type_ (GetListingQualityType | Unset):  Default: GetListingQualityType.ALL.
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingQualityResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
hotel_id=hotel_id,
type_=type_,
wait=wait,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    hotel_id: str | Unset = UNSET,
    type_: GetListingQualityType | Unset = GetListingQualityType.ALL,
    wait: bool | Unset = UNSET,

) -> Error | GetListingQualityResponse200 | None:
    r""" Get a listing's quality on every channel

     The listing's quality on each channel it is connected to — Airbnb, Booking.com and Expedia — in one
    call. Each channel's entry is exactly what that channel's own quality route answers (`GET
    /v1/channels/airbnb/listings/{id}/quality`, `GET /v1/channels/booking/listings/{id}/quality`, `GET
    /v1/channels/expedia/listings/{id}/quality`), with a `status`.

    A channel the listing is connected to is never left out: when it cannot be read its entry is
    `status: \"unavailable\"` with the channel's error (code, message, fix) and the HTTP status it
    answered with. Expedia's read is a Partner Central job: when it is still running its entry is
    `status: \"pending\"` with `jobId` and `poll` (`?wait=false` queues it and answers at once).
    Channels the listing is not on are listed in `notConnected`. Vrbo has no quality read.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):
        hotel_id (str | Unset):
        type_ (GetListingQualityType | Unset):  Default: GetListingQualityType.ALL.
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingQualityResponse200
     """


    return sync_detailed(
        id=id,
client=client,
hotel_id=hotel_id,
type_=type_,
wait=wait,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    hotel_id: str | Unset = UNSET,
    type_: GetListingQualityType | Unset = GetListingQualityType.ALL,
    wait: bool | Unset = UNSET,

) -> Response[Error | GetListingQualityResponse200]:
    r""" Get a listing's quality on every channel

     The listing's quality on each channel it is connected to — Airbnb, Booking.com and Expedia — in one
    call. Each channel's entry is exactly what that channel's own quality route answers (`GET
    /v1/channels/airbnb/listings/{id}/quality`, `GET /v1/channels/booking/listings/{id}/quality`, `GET
    /v1/channels/expedia/listings/{id}/quality`), with a `status`.

    A channel the listing is connected to is never left out: when it cannot be read its entry is
    `status: \"unavailable\"` with the channel's error (code, message, fix) and the HTTP status it
    answered with. Expedia's read is a Partner Central job: when it is still running its entry is
    `status: \"pending\"` with `jobId` and `poll` (`?wait=false` queues it and answers at once).
    Channels the listing is not on are listed in `notConnected`. Vrbo has no quality read.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):
        hotel_id (str | Unset):
        type_ (GetListingQualityType | Unset):  Default: GetListingQualityType.ALL.
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingQualityResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
hotel_id=hotel_id,
type_=type_,
wait=wait,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    hotel_id: str | Unset = UNSET,
    type_: GetListingQualityType | Unset = GetListingQualityType.ALL,
    wait: bool | Unset = UNSET,

) -> Error | GetListingQualityResponse200 | None:
    r""" Get a listing's quality on every channel

     The listing's quality on each channel it is connected to — Airbnb, Booking.com and Expedia — in one
    call. Each channel's entry is exactly what that channel's own quality route answers (`GET
    /v1/channels/airbnb/listings/{id}/quality`, `GET /v1/channels/booking/listings/{id}/quality`, `GET
    /v1/channels/expedia/listings/{id}/quality`), with a `status`.

    A channel the listing is connected to is never left out: when it cannot be read its entry is
    `status: \"unavailable\"` with the channel's error (code, message, fix) and the HTTP status it
    answered with. Expedia's read is a Partner Central job: when it is still running its entry is
    `status: \"pending\"` with `jobId` and `poll` (`?wait=false` queues it and answers at once).
    Channels the listing is not on are listed in `notConnected`. Vrbo has no quality read.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):
        hotel_id (str | Unset):
        type_ (GetListingQualityType | Unset):  Default: GetListingQualityType.ALL.
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingQualityResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
hotel_id=hotel_id,
type_=type_,
wait=wait,

    )).parsed
