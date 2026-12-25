from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_booking_listing_rooms_body import UpdateBookingListingRoomsBody
from ...models.update_booking_listing_rooms_response_200 import UpdateBookingListingRoomsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateBookingListingRoomsBody,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/booking/listings/{id}/rooms".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateBookingListingRoomsResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateBookingListingRoomsResponse200.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateBookingListingRoomsResponse200]:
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
    body: UpdateBookingListingRoomsBody,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | UpdateBookingListingRoomsResponse200]:
    """ Set the Booking.com rooms

     Set the bedrooms and living rooms with their beds — Airbnb's `room_type` and `beds[{type,
    quantity}]`. Booking.com sub-rooms have no ids of their own, so this is the whole layout (like
    Expedia's room-type `spaces`): it replaces what Booking.com has, and each room gets exactly the beds
    sent. A single-room unit type takes one `studio`; an Apartment, Holiday Home and the like take
    bedrooms and living rooms; a layout of the other kind is refused with `422 invalid_params` before
    anything is sent. The layout already in place sends nothing (`changed: false`). The answer is the
    layout read back from Booking.com; `previous` is the one before.

    What lands is also stored on the listing, so a later `POST /v1/listings/{id}/publish/booking` sends
    the same instead of reverting it (`storedOnListingId`).

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UpdateBookingListingRoomsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateBookingListingRoomsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
hotel_id=hotel_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBookingListingRoomsBody,
    hotel_id: str | Unset = UNSET,

) -> Error | UpdateBookingListingRoomsResponse200 | None:
    """ Set the Booking.com rooms

     Set the bedrooms and living rooms with their beds — Airbnb's `room_type` and `beds[{type,
    quantity}]`. Booking.com sub-rooms have no ids of their own, so this is the whole layout (like
    Expedia's room-type `spaces`): it replaces what Booking.com has, and each room gets exactly the beds
    sent. A single-room unit type takes one `studio`; an Apartment, Holiday Home and the like take
    bedrooms and living rooms; a layout of the other kind is refused with `422 invalid_params` before
    anything is sent. The layout already in place sends nothing (`changed: false`). The answer is the
    layout read back from Booking.com; `previous` is the one before.

    What lands is also stored on the listing, so a later `POST /v1/listings/{id}/publish/booking` sends
    the same instead of reverting it (`storedOnListingId`).

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UpdateBookingListingRoomsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateBookingListingRoomsResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBookingListingRoomsBody,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | UpdateBookingListingRoomsResponse200]:
    """ Set the Booking.com rooms

     Set the bedrooms and living rooms with their beds — Airbnb's `room_type` and `beds[{type,
    quantity}]`. Booking.com sub-rooms have no ids of their own, so this is the whole layout (like
    Expedia's room-type `spaces`): it replaces what Booking.com has, and each room gets exactly the beds
    sent. A single-room unit type takes one `studio`; an Apartment, Holiday Home and the like take
    bedrooms and living rooms; a layout of the other kind is refused with `422 invalid_params` before
    anything is sent. The layout already in place sends nothing (`changed: false`). The answer is the
    layout read back from Booking.com; `previous` is the one before.

    What lands is also stored on the listing, so a later `POST /v1/listings/{id}/publish/booking` sends
    the same instead of reverting it (`storedOnListingId`).

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UpdateBookingListingRoomsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateBookingListingRoomsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
hotel_id=hotel_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBookingListingRoomsBody,
    hotel_id: str | Unset = UNSET,

) -> Error | UpdateBookingListingRoomsResponse200 | None:
    """ Set the Booking.com rooms

     Set the bedrooms and living rooms with their beds — Airbnb's `room_type` and `beds[{type,
    quantity}]`. Booking.com sub-rooms have no ids of their own, so this is the whole layout (like
    Expedia's room-type `spaces`): it replaces what Booking.com has, and each room gets exactly the beds
    sent. A single-room unit type takes one `studio`; an Apartment, Holiday Home and the like take
    bedrooms and living rooms; a layout of the other kind is refused with `422 invalid_params` before
    anything is sent. The layout already in place sends nothing (`changed: false`). The answer is the
    layout read back from Booking.com; `previous` is the one before.

    What lands is also stored on the listing, so a later `POST /v1/listings/{id}/publish/booking` sends
    the same instead of reverting it (`storedOnListingId`).

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UpdateBookingListingRoomsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateBookingListingRoomsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
