from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.booking_content_response import BookingContentResponse
from ...models.error import Error
from ...models.get_booking_content_type import GetBookingContentType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    property_id: str,
    type_: GetBookingContentType | Unset = GetBookingContentType.PHOTOS,
    room_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["property_id"] = property_id

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["room_id"] = room_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/booking/content",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BookingContentResponse | Error | None:
    if response.status_code == 200:
        response_200 = BookingContentResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BookingContentResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    property_id: str,
    type_: GetBookingContentType | Unset = GetBookingContentType.PHOTOS,
    room_id: str | Unset = UNSET,

) -> Response[BookingContentResponse | Error]:
    r""" Get Booking.com content

     Read one kind of content for a Booking.com property, straight from Booking.com.

    | `type` | What it is |
    |---|---|
    | `photos` | The property's photos, across every page of Booking.com's photo list (if Repull has to
    stop early the answer says `truncated: true` with `truncatedReason`). Add `room_id` to read one
    room's gallery. To delete photos, set the order, the main photo or tags, use
    `/v1/channels/booking/listings/{id}/photos` (and `/photos/order`, `/photos/cover`), the same photo
    routes Airbnb and Vrbo have. |
    | `facilities` | Property facilities, or a room's with `room_id`. `GET` returns Booking.com's id
    with `name` — Booking.com's own name for it (`PARKING`, `WIRELESS_LAN`), from its Facilities meta
    list — and `category: null` (Booking.com's official API has no facility categories). Write back with
    the ids. |
    | `description` | The property description. Booking.com rewrites what you send into its own
    multilingual copy; allow about 3 hours to appear. |
    | `settings` | House rules, pets, children, damage deposit, invoice recipient, booking model. |
    | `policies` | Cancellation and prepayment policies. |
    | `licences` | The region's licence rules and the licence on file. |
    | `checkin_methods` | How guests get in (holiday homes). |
    | `contacts` | Who Booking.com contacts about the property. |

    `amenities` is accepted as another name for `facilities`, and `descriptions` for `description`.

    **Properties connected through the Booking.com Extranet login.** Booking.com's content API does not
    answer for them, so `facilities` and `policies` come from what Repull reads off the Extranet once a
    day, in the same shape, with `source: \"extranet\"` and `readAt`. Facilities list only what is
    present, with each one's `name` and `category`; `room_id` returns that room's amenities. Policies
    add each policy's `name`, `prepaymentDescription`, `nonRefundable` and the `ratePlans` that use it
    (`policyCode` is null), and the response adds `rules`: check-in and check-out times, house rules,
    children, age limit, internet, parking, damage deposit, extra charges, accepted cards and how guests
    get in. Other types, and every write, answer `422 not_available_on_extranet`; before the first read,
    `409 content_not_synced`. Neither means the connection needs reconnecting.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        property_id (str):
        type_ (GetBookingContentType | Unset):  Default: GetBookingContentType.PHOTOS.
        room_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BookingContentResponse | Error]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
type_=type_,
room_id=room_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    property_id: str,
    type_: GetBookingContentType | Unset = GetBookingContentType.PHOTOS,
    room_id: str | Unset = UNSET,

) -> BookingContentResponse | Error | None:
    r""" Get Booking.com content

     Read one kind of content for a Booking.com property, straight from Booking.com.

    | `type` | What it is |
    |---|---|
    | `photos` | The property's photos, across every page of Booking.com's photo list (if Repull has to
    stop early the answer says `truncated: true` with `truncatedReason`). Add `room_id` to read one
    room's gallery. To delete photos, set the order, the main photo or tags, use
    `/v1/channels/booking/listings/{id}/photos` (and `/photos/order`, `/photos/cover`), the same photo
    routes Airbnb and Vrbo have. |
    | `facilities` | Property facilities, or a room's with `room_id`. `GET` returns Booking.com's id
    with `name` — Booking.com's own name for it (`PARKING`, `WIRELESS_LAN`), from its Facilities meta
    list — and `category: null` (Booking.com's official API has no facility categories). Write back with
    the ids. |
    | `description` | The property description. Booking.com rewrites what you send into its own
    multilingual copy; allow about 3 hours to appear. |
    | `settings` | House rules, pets, children, damage deposit, invoice recipient, booking model. |
    | `policies` | Cancellation and prepayment policies. |
    | `licences` | The region's licence rules and the licence on file. |
    | `checkin_methods` | How guests get in (holiday homes). |
    | `contacts` | Who Booking.com contacts about the property. |

    `amenities` is accepted as another name for `facilities`, and `descriptions` for `description`.

    **Properties connected through the Booking.com Extranet login.** Booking.com's content API does not
    answer for them, so `facilities` and `policies` come from what Repull reads off the Extranet once a
    day, in the same shape, with `source: \"extranet\"` and `readAt`. Facilities list only what is
    present, with each one's `name` and `category`; `room_id` returns that room's amenities. Policies
    add each policy's `name`, `prepaymentDescription`, `nonRefundable` and the `ratePlans` that use it
    (`policyCode` is null), and the response adds `rules`: check-in and check-out times, house rules,
    children, age limit, internet, parking, damage deposit, extra charges, accepted cards and how guests
    get in. Other types, and every write, answer `422 not_available_on_extranet`; before the first read,
    `409 content_not_synced`. Neither means the connection needs reconnecting.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        property_id (str):
        type_ (GetBookingContentType | Unset):  Default: GetBookingContentType.PHOTOS.
        room_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BookingContentResponse | Error
     """


    return sync_detailed(
        client=client,
property_id=property_id,
type_=type_,
room_id=room_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    property_id: str,
    type_: GetBookingContentType | Unset = GetBookingContentType.PHOTOS,
    room_id: str | Unset = UNSET,

) -> Response[BookingContentResponse | Error]:
    r""" Get Booking.com content

     Read one kind of content for a Booking.com property, straight from Booking.com.

    | `type` | What it is |
    |---|---|
    | `photos` | The property's photos, across every page of Booking.com's photo list (if Repull has to
    stop early the answer says `truncated: true` with `truncatedReason`). Add `room_id` to read one
    room's gallery. To delete photos, set the order, the main photo or tags, use
    `/v1/channels/booking/listings/{id}/photos` (and `/photos/order`, `/photos/cover`), the same photo
    routes Airbnb and Vrbo have. |
    | `facilities` | Property facilities, or a room's with `room_id`. `GET` returns Booking.com's id
    with `name` — Booking.com's own name for it (`PARKING`, `WIRELESS_LAN`), from its Facilities meta
    list — and `category: null` (Booking.com's official API has no facility categories). Write back with
    the ids. |
    | `description` | The property description. Booking.com rewrites what you send into its own
    multilingual copy; allow about 3 hours to appear. |
    | `settings` | House rules, pets, children, damage deposit, invoice recipient, booking model. |
    | `policies` | Cancellation and prepayment policies. |
    | `licences` | The region's licence rules and the licence on file. |
    | `checkin_methods` | How guests get in (holiday homes). |
    | `contacts` | Who Booking.com contacts about the property. |

    `amenities` is accepted as another name for `facilities`, and `descriptions` for `description`.

    **Properties connected through the Booking.com Extranet login.** Booking.com's content API does not
    answer for them, so `facilities` and `policies` come from what Repull reads off the Extranet once a
    day, in the same shape, with `source: \"extranet\"` and `readAt`. Facilities list only what is
    present, with each one's `name` and `category`; `room_id` returns that room's amenities. Policies
    add each policy's `name`, `prepaymentDescription`, `nonRefundable` and the `ratePlans` that use it
    (`policyCode` is null), and the response adds `rules`: check-in and check-out times, house rules,
    children, age limit, internet, parking, damage deposit, extra charges, accepted cards and how guests
    get in. Other types, and every write, answer `422 not_available_on_extranet`; before the first read,
    `409 content_not_synced`. Neither means the connection needs reconnecting.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        property_id (str):
        type_ (GetBookingContentType | Unset):  Default: GetBookingContentType.PHOTOS.
        room_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BookingContentResponse | Error]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
type_=type_,
room_id=room_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    property_id: str,
    type_: GetBookingContentType | Unset = GetBookingContentType.PHOTOS,
    room_id: str | Unset = UNSET,

) -> BookingContentResponse | Error | None:
    r""" Get Booking.com content

     Read one kind of content for a Booking.com property, straight from Booking.com.

    | `type` | What it is |
    |---|---|
    | `photos` | The property's photos, across every page of Booking.com's photo list (if Repull has to
    stop early the answer says `truncated: true` with `truncatedReason`). Add `room_id` to read one
    room's gallery. To delete photos, set the order, the main photo or tags, use
    `/v1/channels/booking/listings/{id}/photos` (and `/photos/order`, `/photos/cover`), the same photo
    routes Airbnb and Vrbo have. |
    | `facilities` | Property facilities, or a room's with `room_id`. `GET` returns Booking.com's id
    with `name` — Booking.com's own name for it (`PARKING`, `WIRELESS_LAN`), from its Facilities meta
    list — and `category: null` (Booking.com's official API has no facility categories). Write back with
    the ids. |
    | `description` | The property description. Booking.com rewrites what you send into its own
    multilingual copy; allow about 3 hours to appear. |
    | `settings` | House rules, pets, children, damage deposit, invoice recipient, booking model. |
    | `policies` | Cancellation and prepayment policies. |
    | `licences` | The region's licence rules and the licence on file. |
    | `checkin_methods` | How guests get in (holiday homes). |
    | `contacts` | Who Booking.com contacts about the property. |

    `amenities` is accepted as another name for `facilities`, and `descriptions` for `description`.

    **Properties connected through the Booking.com Extranet login.** Booking.com's content API does not
    answer for them, so `facilities` and `policies` come from what Repull reads off the Extranet once a
    day, in the same shape, with `source: \"extranet\"` and `readAt`. Facilities list only what is
    present, with each one's `name` and `category`; `room_id` returns that room's amenities. Policies
    add each policy's `name`, `prepaymentDescription`, `nonRefundable` and the `ratePlans` that use it
    (`policyCode` is null), and the response adds `rules`: check-in and check-out times, house rules,
    children, age limit, internet, parking, damage deposit, extra charges, accepted cards and how guests
    get in. Other types, and every write, answer `422 not_available_on_extranet`; before the first read,
    `409 content_not_synced`. Neither means the connection needs reconnecting.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        property_id (str):
        type_ (GetBookingContentType | Unset):  Default: GetBookingContentType.PHOTOS.
        room_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BookingContentResponse | Error
     """


    return (await asyncio_detailed(
        client=client,
property_id=property_id,
type_=type_,
room_id=room_id,

    )).parsed
