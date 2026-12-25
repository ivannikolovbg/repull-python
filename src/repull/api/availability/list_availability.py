from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_availability_channel import ListAvailabilityChannel
from ...models.list_availability_include import ListAvailabilityInclude
from ...models.list_availability_response_200 import ListAvailabilityResponse200
from ...models.list_availability_source import ListAvailabilitySource
from ...types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime



def _get_kwargs(
    *,
    listing_ids: str,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: ListAvailabilitySource | Unset = ListAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: ListAvailabilityInclude | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    channel: ListAvailabilityChannel | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["listing_ids"] = listing_ids

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["number_of_days"] = number_of_days

    json_source: str | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = source.value

    params["source"] = json_source

    params["room_level"] = room_level

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include.value

    params["include"] = json_include

    params["hotel_id"] = hotel_id

    json_channel: str | Unset = UNSET
    if not isinstance(channel, Unset):
        json_channel = channel.value

    params["channel"] = json_channel


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/availability",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListAvailabilityResponse200 | None:
    if response.status_code == 200:
        response_200 = ListAvailabilityResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListAvailabilityResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    listing_ids: str,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: ListAvailabilitySource | Unset = ListAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: ListAvailabilityInclude | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    channel: ListAvailabilityChannel | Unset = UNSET,

) -> Response[Error | ListAvailabilityResponse200]:
    """ Get availability for several properties

     The calendars of up to 50 listings in one call. Each entry of `data` is what `GET
    /v1/availability/{propertyId}` returns for that listing; a listing that cannot be read is listed in
    `errors` with the status and error it would get alone, and the others still answer.

    With `source=channel`, listings in the same Booking.com property are read in ONE Booking.com call —
    a whole property costs what `GET /v1/channels/booking/availability` costs, not one call per room.

    Args:
        listing_ids (str):
        from_ (datetime.date):
        to (datetime.date):
        number_of_days (int | Unset):
        source (ListAvailabilitySource | Unset):  Default: ListAvailabilitySource.STORED.
        room_level (bool | Unset):  Default: True.
        include (ListAvailabilityInclude | Unset):
        hotel_id (str | Unset):
        channel (ListAvailabilityChannel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAvailabilityResponse200]
     """


    kwargs = _get_kwargs(
        listing_ids=listing_ids,
from_=from_,
to=to,
number_of_days=number_of_days,
source=source,
room_level=room_level,
include=include,
hotel_id=hotel_id,
channel=channel,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    listing_ids: str,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: ListAvailabilitySource | Unset = ListAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: ListAvailabilityInclude | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    channel: ListAvailabilityChannel | Unset = UNSET,

) -> Error | ListAvailabilityResponse200 | None:
    """ Get availability for several properties

     The calendars of up to 50 listings in one call. Each entry of `data` is what `GET
    /v1/availability/{propertyId}` returns for that listing; a listing that cannot be read is listed in
    `errors` with the status and error it would get alone, and the others still answer.

    With `source=channel`, listings in the same Booking.com property are read in ONE Booking.com call —
    a whole property costs what `GET /v1/channels/booking/availability` costs, not one call per room.

    Args:
        listing_ids (str):
        from_ (datetime.date):
        to (datetime.date):
        number_of_days (int | Unset):
        source (ListAvailabilitySource | Unset):  Default: ListAvailabilitySource.STORED.
        room_level (bool | Unset):  Default: True.
        include (ListAvailabilityInclude | Unset):
        hotel_id (str | Unset):
        channel (ListAvailabilityChannel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAvailabilityResponse200
     """


    return sync_detailed(
        client=client,
listing_ids=listing_ids,
from_=from_,
to=to,
number_of_days=number_of_days,
source=source,
room_level=room_level,
include=include,
hotel_id=hotel_id,
channel=channel,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    listing_ids: str,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: ListAvailabilitySource | Unset = ListAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: ListAvailabilityInclude | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    channel: ListAvailabilityChannel | Unset = UNSET,

) -> Response[Error | ListAvailabilityResponse200]:
    """ Get availability for several properties

     The calendars of up to 50 listings in one call. Each entry of `data` is what `GET
    /v1/availability/{propertyId}` returns for that listing; a listing that cannot be read is listed in
    `errors` with the status and error it would get alone, and the others still answer.

    With `source=channel`, listings in the same Booking.com property are read in ONE Booking.com call —
    a whole property costs what `GET /v1/channels/booking/availability` costs, not one call per room.

    Args:
        listing_ids (str):
        from_ (datetime.date):
        to (datetime.date):
        number_of_days (int | Unset):
        source (ListAvailabilitySource | Unset):  Default: ListAvailabilitySource.STORED.
        room_level (bool | Unset):  Default: True.
        include (ListAvailabilityInclude | Unset):
        hotel_id (str | Unset):
        channel (ListAvailabilityChannel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAvailabilityResponse200]
     """


    kwargs = _get_kwargs(
        listing_ids=listing_ids,
from_=from_,
to=to,
number_of_days=number_of_days,
source=source,
room_level=room_level,
include=include,
hotel_id=hotel_id,
channel=channel,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    listing_ids: str,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: ListAvailabilitySource | Unset = ListAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: ListAvailabilityInclude | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    channel: ListAvailabilityChannel | Unset = UNSET,

) -> Error | ListAvailabilityResponse200 | None:
    """ Get availability for several properties

     The calendars of up to 50 listings in one call. Each entry of `data` is what `GET
    /v1/availability/{propertyId}` returns for that listing; a listing that cannot be read is listed in
    `errors` with the status and error it would get alone, and the others still answer.

    With `source=channel`, listings in the same Booking.com property are read in ONE Booking.com call —
    a whole property costs what `GET /v1/channels/booking/availability` costs, not one call per room.

    Args:
        listing_ids (str):
        from_ (datetime.date):
        to (datetime.date):
        number_of_days (int | Unset):
        source (ListAvailabilitySource | Unset):  Default: ListAvailabilitySource.STORED.
        room_level (bool | Unset):  Default: True.
        include (ListAvailabilityInclude | Unset):
        hotel_id (str | Unset):
        channel (ListAvailabilityChannel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAvailabilityResponse200
     """


    return (await asyncio_detailed(
        client=client,
listing_ids=listing_ids,
from_=from_,
to=to,
number_of_days=number_of_days,
source=source,
room_level=room_level,
include=include,
hotel_id=hotel_id,
channel=channel,

    )).parsed
