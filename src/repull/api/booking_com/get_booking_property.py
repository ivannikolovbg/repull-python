from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/booking/properties/{id}".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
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

) -> Response[Any | Error]:
    """ Get Booking.com connection for a listing

     Return the Booking.com connection record(s) for a Repull listing — the linked Booking hotel id, sync
    flags, markup, sync category, suspension state, and the Booking room the mapping runs through.

    `id` is a **Repull listing id**, not a Booking.com hotel id, despite the `properties` segment. (The
    hotel-id surface is `/v1/channels/booking/availability`.) The mapping is read from wherever the
    Connect flow recorded it — `listings_booking_rooms` for anything mapped through `POST
    /v1/connect/booking/map-rooms`, which is essentially every live mapping. A listing on a room of a
    property connected through the Booking.com Extranet login is returned the same way, as `GET
    /v1/channels/booking/properties` lists it (each row's `id` is then the Extranet connection's id).

    An ARRAY, because one listing can be published under several Booking.com properties at once;
    `mappedVia` says which record carries each mapping. A listing with no Booking.com mapping returns
    404, and the message says which id space the path takes.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    """ Get Booking.com connection for a listing

     Return the Booking.com connection record(s) for a Repull listing — the linked Booking hotel id, sync
    flags, markup, sync category, suspension state, and the Booking room the mapping runs through.

    `id` is a **Repull listing id**, not a Booking.com hotel id, despite the `properties` segment. (The
    hotel-id surface is `/v1/channels/booking/availability`.) The mapping is read from wherever the
    Connect flow recorded it — `listings_booking_rooms` for anything mapped through `POST
    /v1/connect/booking/map-rooms`, which is essentially every live mapping. A listing on a room of a
    property connected through the Booking.com Extranet login is returned the same way, as `GET
    /v1/channels/booking/properties` lists it (each row's `id` is then the Extranet connection's id).

    An ARRAY, because one listing can be published under several Booking.com properties at once;
    `mappedVia` says which record carries each mapping. A listing with no Booking.com mapping returns
    404, and the message says which id space the path takes.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error]:
    """ Get Booking.com connection for a listing

     Return the Booking.com connection record(s) for a Repull listing — the linked Booking hotel id, sync
    flags, markup, sync category, suspension state, and the Booking room the mapping runs through.

    `id` is a **Repull listing id**, not a Booking.com hotel id, despite the `properties` segment. (The
    hotel-id surface is `/v1/channels/booking/availability`.) The mapping is read from wherever the
    Connect flow recorded it — `listings_booking_rooms` for anything mapped through `POST
    /v1/connect/booking/map-rooms`, which is essentially every live mapping. A listing on a room of a
    property connected through the Booking.com Extranet login is returned the same way, as `GET
    /v1/channels/booking/properties` lists it (each row's `id` is then the Extranet connection's id).

    An ARRAY, because one listing can be published under several Booking.com properties at once;
    `mappedVia` says which record carries each mapping. A listing with no Booking.com mapping returns
    404, and the message says which id space the path takes.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    """ Get Booking.com connection for a listing

     Return the Booking.com connection record(s) for a Repull listing — the linked Booking hotel id, sync
    flags, markup, sync category, suspension state, and the Booking room the mapping runs through.

    `id` is a **Repull listing id**, not a Booking.com hotel id, despite the `properties` segment. (The
    hotel-id surface is `/v1/channels/booking/availability`.) The mapping is read from wherever the
    Connect flow recorded it — `listings_booking_rooms` for anything mapped through `POST
    /v1/connect/booking/map-rooms`, which is essentially every live mapping. A listing on a room of a
    property connected through the Booking.com Extranet login is returned the same way, as `GET
    /v1/channels/booking/properties` lists it (each row's `id` is then the Extranet connection's id).

    An ARRAY, because one listing can be published under several Booking.com properties at once;
    `mappedVia` says which record carries each mapping. A listing with no Booking.com mapping returns
    404, and the message says which id space the path takes.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
