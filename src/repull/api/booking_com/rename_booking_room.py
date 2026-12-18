from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.booking_room_rename_request import BookingRoomRenameRequest
from ...models.booking_room_rename_response import BookingRoomRenameResponse
from ...models.booking_room_settings_response import BookingRoomSettingsResponse
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    room_id: str,
    *,
    body: BookingRoomRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/channels/booking/properties/{id}/rooms/{room_id}".format(id=quote(str(id), safe=""),room_id=quote(str(room_id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error | None:
    if response.status_code == 200:
        def _parse_response_200(data: object) -> BookingRoomRenameResponse | BookingRoomSettingsResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = BookingRoomRenameResponse.from_dict(data)



                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_1 = BookingRoomSettingsResponse.from_dict(data)



            return response_200_type_1

        response_200 = _parse_response_200(response.json())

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

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    room_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BookingRoomRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> Response[Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error]:
    r""" Change a Booking.com room: name, occupancy, bathrooms

     Change a Booking.com room's name (and unit type), its occupancy (max guests, adults, children) and
    its bathrooms, without touching anything else. Send any combination.

    ## Occupancy and bathrooms

    `maxGuests`, `maxAdults` and `maxChildren` go to the room's occupancy on Booking.com; adults and
    children can't be more than guests, and infants stay as they are. `bathrooms` sets how many
    bathrooms the room has, keeping the ones Booking.com already has and where they are;
    `bathroomDetails` sets the exact list (`[{\"type\": \"private\", \"location\": \"ensuite\"}]`, `[]`
    for none). The room is read back and the answer is what Booking.com holds
    (`BookingRoomSettingsResponse`). The same values are stored on the listing that owns the room
    (`storedOnListingId`), so a later `POST /v1/listings/{id}/publish/booking` sends them again instead
    of reverting them. To set them on the listing first and publish later, use `PUT
    /v1/listings/{id}/content` with `occupancy.maxAdults`, `occupancy.maxChildren`,
    `occupancy.bathroomDetails`.

    When one part lands and Booking.com refuses another, the answer is 200 with `errors` naming the
    refused part and Booking.com's reason; when nothing lands it is `422 booking_rejected`.

    ## Name

    Give a Booking.com room a new name, and optionally a new unit type, without touching anything else.
    Only the name (and, for a type change, the type) is sent to Booking.com: never prices, availability
    or restrictions.

    `id` is a **Repull listing id** (as on `GET /v1/channels/booking/properties/{id}/rooms`); `roomId`
    is the Booking.com `roomId` from that endpoint. Any room of the listing's property can be renamed.

    Booking.com names rooms from a fixed list per unit type, not free text. Send `unitNameId`, or `name`
    with the exact text of a name. `GET /v1/channels/booking/properties/{id}/rooms/{roomId}/names` lists
    the names the room can take. A name that states a bedroom count (\"Two-Bedroom Apartment\", \"Studio
    Apartment\" = none) must match the room's bedrooms on Booking.com.

    To change the unit type too, send `unitTypeId` with a name of that type. Booking.com changes the
    type on the same room; the room's beds and sub-rooms stay as they are.

    After the change the room is read back from Booking.com and the name it now holds is returned.
    Repull's stored copy of the room is updated, so `GET …/rooms` shows the new name. Sending the name
    the room already has changes nothing (`changed: false`).

    Refusals: `409 room_name_taken` (another room of the property has this name), `422
    invalid_unit_name` (not a name for this unit type or bedroom count; `valid_values` lists the right
    ones), `422 invalid_unit_type`, `422 not_available_on_extranet` (property connected through the
    Extranet login), `403 insufficient_access` (Booking.com refused Repull access to the property's
    rooms), `403 listing_inactive`, `409 ambiguous_booking_mapping` (listing on several properties: pass
    `?hotel_id=`), `422 booking_rejected`.

    Args:
        id (int):
        room_id (str):
        hotel_id (str | Unset):
        body (BookingRoomRenameRequest): Body of `PATCH
            /v1/channels/booking/properties/{id}/rooms/{roomId}`. Send any of: a new name
            (`unitNameId` or `name`, optionally with `unitTypeId`); the room's occupancy (`maxGuests`,
            `maxAdults`, `maxChildren`); its bathrooms (`bathrooms` as a count, or `bathroomDetails`
            as the layout). Any other field is refused: prices, availability and restrictions are
            never sent from here.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error]
     """


    kwargs = _get_kwargs(
        id=id,
room_id=room_id,
body=body,
hotel_id=hotel_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    room_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BookingRoomRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error | None:
    r""" Change a Booking.com room: name, occupancy, bathrooms

     Change a Booking.com room's name (and unit type), its occupancy (max guests, adults, children) and
    its bathrooms, without touching anything else. Send any combination.

    ## Occupancy and bathrooms

    `maxGuests`, `maxAdults` and `maxChildren` go to the room's occupancy on Booking.com; adults and
    children can't be more than guests, and infants stay as they are. `bathrooms` sets how many
    bathrooms the room has, keeping the ones Booking.com already has and where they are;
    `bathroomDetails` sets the exact list (`[{\"type\": \"private\", \"location\": \"ensuite\"}]`, `[]`
    for none). The room is read back and the answer is what Booking.com holds
    (`BookingRoomSettingsResponse`). The same values are stored on the listing that owns the room
    (`storedOnListingId`), so a later `POST /v1/listings/{id}/publish/booking` sends them again instead
    of reverting them. To set them on the listing first and publish later, use `PUT
    /v1/listings/{id}/content` with `occupancy.maxAdults`, `occupancy.maxChildren`,
    `occupancy.bathroomDetails`.

    When one part lands and Booking.com refuses another, the answer is 200 with `errors` naming the
    refused part and Booking.com's reason; when nothing lands it is `422 booking_rejected`.

    ## Name

    Give a Booking.com room a new name, and optionally a new unit type, without touching anything else.
    Only the name (and, for a type change, the type) is sent to Booking.com: never prices, availability
    or restrictions.

    `id` is a **Repull listing id** (as on `GET /v1/channels/booking/properties/{id}/rooms`); `roomId`
    is the Booking.com `roomId` from that endpoint. Any room of the listing's property can be renamed.

    Booking.com names rooms from a fixed list per unit type, not free text. Send `unitNameId`, or `name`
    with the exact text of a name. `GET /v1/channels/booking/properties/{id}/rooms/{roomId}/names` lists
    the names the room can take. A name that states a bedroom count (\"Two-Bedroom Apartment\", \"Studio
    Apartment\" = none) must match the room's bedrooms on Booking.com.

    To change the unit type too, send `unitTypeId` with a name of that type. Booking.com changes the
    type on the same room; the room's beds and sub-rooms stay as they are.

    After the change the room is read back from Booking.com and the name it now holds is returned.
    Repull's stored copy of the room is updated, so `GET …/rooms` shows the new name. Sending the name
    the room already has changes nothing (`changed: false`).

    Refusals: `409 room_name_taken` (another room of the property has this name), `422
    invalid_unit_name` (not a name for this unit type or bedroom count; `valid_values` lists the right
    ones), `422 invalid_unit_type`, `422 not_available_on_extranet` (property connected through the
    Extranet login), `403 insufficient_access` (Booking.com refused Repull access to the property's
    rooms), `403 listing_inactive`, `409 ambiguous_booking_mapping` (listing on several properties: pass
    `?hotel_id=`), `422 booking_rejected`.

    Args:
        id (int):
        room_id (str):
        hotel_id (str | Unset):
        body (BookingRoomRenameRequest): Body of `PATCH
            /v1/channels/booking/properties/{id}/rooms/{roomId}`. Send any of: a new name
            (`unitNameId` or `name`, optionally with `unitTypeId`); the room's occupancy (`maxGuests`,
            `maxAdults`, `maxChildren`); its bathrooms (`bathrooms` as a count, or `bathroomDetails`
            as the layout). Any other field is refused: prices, availability and restrictions are
            never sent from here.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error
     """


    return sync_detailed(
        id=id,
room_id=room_id,
client=client,
body=body,
hotel_id=hotel_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    room_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BookingRoomRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> Response[Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error]:
    r""" Change a Booking.com room: name, occupancy, bathrooms

     Change a Booking.com room's name (and unit type), its occupancy (max guests, adults, children) and
    its bathrooms, without touching anything else. Send any combination.

    ## Occupancy and bathrooms

    `maxGuests`, `maxAdults` and `maxChildren` go to the room's occupancy on Booking.com; adults and
    children can't be more than guests, and infants stay as they are. `bathrooms` sets how many
    bathrooms the room has, keeping the ones Booking.com already has and where they are;
    `bathroomDetails` sets the exact list (`[{\"type\": \"private\", \"location\": \"ensuite\"}]`, `[]`
    for none). The room is read back and the answer is what Booking.com holds
    (`BookingRoomSettingsResponse`). The same values are stored on the listing that owns the room
    (`storedOnListingId`), so a later `POST /v1/listings/{id}/publish/booking` sends them again instead
    of reverting them. To set them on the listing first and publish later, use `PUT
    /v1/listings/{id}/content` with `occupancy.maxAdults`, `occupancy.maxChildren`,
    `occupancy.bathroomDetails`.

    When one part lands and Booking.com refuses another, the answer is 200 with `errors` naming the
    refused part and Booking.com's reason; when nothing lands it is `422 booking_rejected`.

    ## Name

    Give a Booking.com room a new name, and optionally a new unit type, without touching anything else.
    Only the name (and, for a type change, the type) is sent to Booking.com: never prices, availability
    or restrictions.

    `id` is a **Repull listing id** (as on `GET /v1/channels/booking/properties/{id}/rooms`); `roomId`
    is the Booking.com `roomId` from that endpoint. Any room of the listing's property can be renamed.

    Booking.com names rooms from a fixed list per unit type, not free text. Send `unitNameId`, or `name`
    with the exact text of a name. `GET /v1/channels/booking/properties/{id}/rooms/{roomId}/names` lists
    the names the room can take. A name that states a bedroom count (\"Two-Bedroom Apartment\", \"Studio
    Apartment\" = none) must match the room's bedrooms on Booking.com.

    To change the unit type too, send `unitTypeId` with a name of that type. Booking.com changes the
    type on the same room; the room's beds and sub-rooms stay as they are.

    After the change the room is read back from Booking.com and the name it now holds is returned.
    Repull's stored copy of the room is updated, so `GET …/rooms` shows the new name. Sending the name
    the room already has changes nothing (`changed: false`).

    Refusals: `409 room_name_taken` (another room of the property has this name), `422
    invalid_unit_name` (not a name for this unit type or bedroom count; `valid_values` lists the right
    ones), `422 invalid_unit_type`, `422 not_available_on_extranet` (property connected through the
    Extranet login), `403 insufficient_access` (Booking.com refused Repull access to the property's
    rooms), `403 listing_inactive`, `409 ambiguous_booking_mapping` (listing on several properties: pass
    `?hotel_id=`), `422 booking_rejected`.

    Args:
        id (int):
        room_id (str):
        hotel_id (str | Unset):
        body (BookingRoomRenameRequest): Body of `PATCH
            /v1/channels/booking/properties/{id}/rooms/{roomId}`. Send any of: a new name
            (`unitNameId` or `name`, optionally with `unitTypeId`); the room's occupancy (`maxGuests`,
            `maxAdults`, `maxChildren`); its bathrooms (`bathrooms` as a count, or `bathroomDetails`
            as the layout). Any other field is refused: prices, availability and restrictions are
            never sent from here.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error]
     """


    kwargs = _get_kwargs(
        id=id,
room_id=room_id,
body=body,
hotel_id=hotel_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    room_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BookingRoomRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error | None:
    r""" Change a Booking.com room: name, occupancy, bathrooms

     Change a Booking.com room's name (and unit type), its occupancy (max guests, adults, children) and
    its bathrooms, without touching anything else. Send any combination.

    ## Occupancy and bathrooms

    `maxGuests`, `maxAdults` and `maxChildren` go to the room's occupancy on Booking.com; adults and
    children can't be more than guests, and infants stay as they are. `bathrooms` sets how many
    bathrooms the room has, keeping the ones Booking.com already has and where they are;
    `bathroomDetails` sets the exact list (`[{\"type\": \"private\", \"location\": \"ensuite\"}]`, `[]`
    for none). The room is read back and the answer is what Booking.com holds
    (`BookingRoomSettingsResponse`). The same values are stored on the listing that owns the room
    (`storedOnListingId`), so a later `POST /v1/listings/{id}/publish/booking` sends them again instead
    of reverting them. To set them on the listing first and publish later, use `PUT
    /v1/listings/{id}/content` with `occupancy.maxAdults`, `occupancy.maxChildren`,
    `occupancy.bathroomDetails`.

    When one part lands and Booking.com refuses another, the answer is 200 with `errors` naming the
    refused part and Booking.com's reason; when nothing lands it is `422 booking_rejected`.

    ## Name

    Give a Booking.com room a new name, and optionally a new unit type, without touching anything else.
    Only the name (and, for a type change, the type) is sent to Booking.com: never prices, availability
    or restrictions.

    `id` is a **Repull listing id** (as on `GET /v1/channels/booking/properties/{id}/rooms`); `roomId`
    is the Booking.com `roomId` from that endpoint. Any room of the listing's property can be renamed.

    Booking.com names rooms from a fixed list per unit type, not free text. Send `unitNameId`, or `name`
    with the exact text of a name. `GET /v1/channels/booking/properties/{id}/rooms/{roomId}/names` lists
    the names the room can take. A name that states a bedroom count (\"Two-Bedroom Apartment\", \"Studio
    Apartment\" = none) must match the room's bedrooms on Booking.com.

    To change the unit type too, send `unitTypeId` with a name of that type. Booking.com changes the
    type on the same room; the room's beds and sub-rooms stay as they are.

    After the change the room is read back from Booking.com and the name it now holds is returned.
    Repull's stored copy of the room is updated, so `GET …/rooms` shows the new name. Sending the name
    the room already has changes nothing (`changed: false`).

    Refusals: `409 room_name_taken` (another room of the property has this name), `422
    invalid_unit_name` (not a name for this unit type or bedroom count; `valid_values` lists the right
    ones), `422 invalid_unit_type`, `422 not_available_on_extranet` (property connected through the
    Extranet login), `403 insufficient_access` (Booking.com refused Repull access to the property's
    rooms), `403 listing_inactive`, `409 ambiguous_booking_mapping` (listing on several properties: pass
    `?hotel_id=`), `422 booking_rejected`.

    Args:
        id (int):
        room_id (str):
        hotel_id (str | Unset):
        body (BookingRoomRenameRequest): Body of `PATCH
            /v1/channels/booking/properties/{id}/rooms/{roomId}`. Send any of: a new name
            (`unitNameId` or `name`, optionally with `unitTypeId`); the room's occupancy (`maxGuests`,
            `maxAdults`, `maxChildren`); its bathrooms (`bathrooms` as a count, or `bathroomDetails`
            as the layout). Any other field is refused: prices, availability and restrictions are
            never sent from here.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BookingRoomRenameResponse | BookingRoomSettingsResponse | Error
     """


    return (await asyncio_detailed(
        id=id,
room_id=room_id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
