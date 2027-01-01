from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.channel_availability import ChannelAvailability
from ...models.error import Error
from ...models.get_availability_channel import GetAvailabilityChannel
from ...models.get_availability_include import GetAvailabilityInclude
from ...models.get_availability_source import GetAvailabilitySource
from ...models.property_availability import PropertyAvailability
from ...models.vrbo_channel_availability import VrboChannelAvailability
from ...types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime



def _get_kwargs(
    property_id: int,
    *,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: GetAvailabilitySource | Unset = GetAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: GetAvailabilityInclude | Unset = UNSET,
    channel: GetAvailabilityChannel | Unset = UNSET,
    vrbo_listing_number: str | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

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

    json_channel: str | Unset = UNSET
    if not isinstance(channel, Unset):
        json_channel = channel.value

    params["channel"] = json_channel

    params["vrboListingNumber"] = vrbo_listing_number

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/availability/{property_id}".format(property_id=quote(str(property_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error | None:
    if response.status_code == 200:
        def _parse_response_200(data: object) -> ChannelAvailability | PropertyAvailability | VrboChannelAvailability:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = PropertyAvailability.from_dict(data)



                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_1 = ChannelAvailability.from_dict(data)



                return response_200_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_2 = VrboChannelAvailability.from_dict(data)



            return response_200_type_2

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    property_id: int,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: GetAvailabilitySource | Unset = GetAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: GetAvailabilityInclude | Unset = UNSET,
    channel: GetAvailabilityChannel | Unset = UNSET,
    vrbo_listing_number: str | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> Response[ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error]:
    """ Get property availability

     Channel-agnostic day-by-day availability calendar for a property over a date window. Returns a thin
    per-date shape — `{ date, available, price, minNights, availableUnits }` — projected from the
    property calendar. `availableUnits` is 1 or 0 for a single home, and the units left for a listing
    with units (a Mews or Cloudbeds room type, a Guesty multi-unit listing). On such a listing each day
    also carries `units: [{ id, available }]` — which unit is free that night, with the ids of the
    listing's `units[]` and a reservation's `unit`.

    The `from` and `to` query params are **required** (ISO `YYYY-MM-DD`, inclusive) — omitting or
    malforming either returns 422. The window is capped at 366 days; longer ranges are truncated to the
    first 366 days.

    **`days` contains only the dates we actually hold calendar data for.** Requested dates with no
    calendar row are listed in `coverage.missingDates` — their availability is unknown. Never treat a
    missing date as bookable: this endpoint deliberately does not synthesise availability, because a
    fabricated open date can be double-booked. A property with no calendar still returns a real 200
    (`days: []`, every date in `coverage.missingDates`), never a 404 — 404 means the property id does
    not exist or belongs to a different workspace.

    Each day carries availability, units left, price, min-nights, `maxNights`, `closedToArrival`,
    `closedToDeparture`, `availabilityType` (`available`, `booked` or `blocked`), the night's `notes`
    and `fullStayRequired`. `price` is the rate the night sells at: for a property on Airbnb, the price
    Airbnb charges for it — the night's own price when it has one, otherwise the listing's weekend price
    on Friday and Saturday nights, otherwise its base price. The response also carries `storedWindow`
    (the first and last date Repull holds for the property) and, for a property on Airbnb,
    `dataFreshness` (when its Airbnb calendar was last synced; `stale: true` with `reason: never_synced`
    and `lastSyncedAt: null` when the listing's calendar was never imported from Airbnb, for example
    because it was connected while unlisted). That is everything the Airbnb channel read (`GET
    /v1/channels/airbnb/listings/{id}/availability`) returned with dates, from the same rows. To
    **write** calendar values — price, availability, minimum and maximum stay, closed to arrival and
    closed to departure — use `PUT /v1/availability/{propertyId}` (or `PATCH /v1/availability/batch`),
    which updates the property calendar and pushes to its connected channels; channel-only settings stay
    on the channel routes.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **`source=channel`** reads Booking.com live for the listing's room instead of the stored calendar —
    the read `GET /v1/channels/booking/availability` makes: one Booking.com call for up to 31 days, and
    for a longer window (up to 366 days) consecutive 31-day calls merged into one calendar, since
    Booking.com answers at most 31 days per read. Each day keeps the fields above and adds
    `roomsToSell`, `booked` and `rates`: per rate plan `ratePlanId` (`booking:<id>`), `price`,
    `occupancyPrices`, `closed`, `minNights`, `maxNights`, `minNightsArrival`, `maxNightsArrival`,
    `closedToArrival`, `closedToDeparture`, `booked`. The read is room level by default;
    `room_level=false` asks Booking.com per rate plan. `include=channel_data` adds Booking.com's answer
    as it came. A listing whose Booking.com room is not mapped answers `422
    channel_source_not_available`, naming `POST /v1/channels/booking/listings/map`. For several listings
    (a whole Booking.com property in one Booking.com call per 31 days) use `GET
    /v1/availability?listing_ids=…`.

    On a **Vrbo** listing `source=channel` reads Vrbo's calendar live — the read `GET
    /v1/channels/vrbo/listings/{id}/availability` makes, one Vrbo read for the window: each day has the
    fields above (`maxNights` is always `null`, Vrbo has none) plus `availabilityType`, `blockedBy`
    (`reservation`, `block`, `ical`) and `reservationRef`. When Vrbo does not return the bookings and
    blocks, `available` is `null` and `warning` says so. `include=channel_data` adds Vrbo's answer. A
    listing on Booking.com and Vrbo needs `channel=booking` or `channel=vrbo` (`422 ambiguous_channel`).

    Args:
        property_id (int):
        from_ (datetime.date):
        to (datetime.date):
        number_of_days (int | Unset):
        source (GetAvailabilitySource | Unset):  Default: GetAvailabilitySource.STORED.
        room_level (bool | Unset):  Default: True.
        include (GetAvailabilityInclude | Unset):
        channel (GetAvailabilityChannel | Unset):
        vrbo_listing_number (str | Unset):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
from_=from_,
to=to,
number_of_days=number_of_days,
source=source,
room_level=room_level,
include=include,
channel=channel,
vrbo_listing_number=vrbo_listing_number,
hotel_id=hotel_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    property_id: int,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: GetAvailabilitySource | Unset = GetAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: GetAvailabilityInclude | Unset = UNSET,
    channel: GetAvailabilityChannel | Unset = UNSET,
    vrbo_listing_number: str | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error | None:
    """ Get property availability

     Channel-agnostic day-by-day availability calendar for a property over a date window. Returns a thin
    per-date shape — `{ date, available, price, minNights, availableUnits }` — projected from the
    property calendar. `availableUnits` is 1 or 0 for a single home, and the units left for a listing
    with units (a Mews or Cloudbeds room type, a Guesty multi-unit listing). On such a listing each day
    also carries `units: [{ id, available }]` — which unit is free that night, with the ids of the
    listing's `units[]` and a reservation's `unit`.

    The `from` and `to` query params are **required** (ISO `YYYY-MM-DD`, inclusive) — omitting or
    malforming either returns 422. The window is capped at 366 days; longer ranges are truncated to the
    first 366 days.

    **`days` contains only the dates we actually hold calendar data for.** Requested dates with no
    calendar row are listed in `coverage.missingDates` — their availability is unknown. Never treat a
    missing date as bookable: this endpoint deliberately does not synthesise availability, because a
    fabricated open date can be double-booked. A property with no calendar still returns a real 200
    (`days: []`, every date in `coverage.missingDates`), never a 404 — 404 means the property id does
    not exist or belongs to a different workspace.

    Each day carries availability, units left, price, min-nights, `maxNights`, `closedToArrival`,
    `closedToDeparture`, `availabilityType` (`available`, `booked` or `blocked`), the night's `notes`
    and `fullStayRequired`. `price` is the rate the night sells at: for a property on Airbnb, the price
    Airbnb charges for it — the night's own price when it has one, otherwise the listing's weekend price
    on Friday and Saturday nights, otherwise its base price. The response also carries `storedWindow`
    (the first and last date Repull holds for the property) and, for a property on Airbnb,
    `dataFreshness` (when its Airbnb calendar was last synced; `stale: true` with `reason: never_synced`
    and `lastSyncedAt: null` when the listing's calendar was never imported from Airbnb, for example
    because it was connected while unlisted). That is everything the Airbnb channel read (`GET
    /v1/channels/airbnb/listings/{id}/availability`) returned with dates, from the same rows. To
    **write** calendar values — price, availability, minimum and maximum stay, closed to arrival and
    closed to departure — use `PUT /v1/availability/{propertyId}` (or `PATCH /v1/availability/batch`),
    which updates the property calendar and pushes to its connected channels; channel-only settings stay
    on the channel routes.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **`source=channel`** reads Booking.com live for the listing's room instead of the stored calendar —
    the read `GET /v1/channels/booking/availability` makes: one Booking.com call for up to 31 days, and
    for a longer window (up to 366 days) consecutive 31-day calls merged into one calendar, since
    Booking.com answers at most 31 days per read. Each day keeps the fields above and adds
    `roomsToSell`, `booked` and `rates`: per rate plan `ratePlanId` (`booking:<id>`), `price`,
    `occupancyPrices`, `closed`, `minNights`, `maxNights`, `minNightsArrival`, `maxNightsArrival`,
    `closedToArrival`, `closedToDeparture`, `booked`. The read is room level by default;
    `room_level=false` asks Booking.com per rate plan. `include=channel_data` adds Booking.com's answer
    as it came. A listing whose Booking.com room is not mapped answers `422
    channel_source_not_available`, naming `POST /v1/channels/booking/listings/map`. For several listings
    (a whole Booking.com property in one Booking.com call per 31 days) use `GET
    /v1/availability?listing_ids=…`.

    On a **Vrbo** listing `source=channel` reads Vrbo's calendar live — the read `GET
    /v1/channels/vrbo/listings/{id}/availability` makes, one Vrbo read for the window: each day has the
    fields above (`maxNights` is always `null`, Vrbo has none) plus `availabilityType`, `blockedBy`
    (`reservation`, `block`, `ical`) and `reservationRef`. When Vrbo does not return the bookings and
    blocks, `available` is `null` and `warning` says so. `include=channel_data` adds Vrbo's answer. A
    listing on Booking.com and Vrbo needs `channel=booking` or `channel=vrbo` (`422 ambiguous_channel`).

    Args:
        property_id (int):
        from_ (datetime.date):
        to (datetime.date):
        number_of_days (int | Unset):
        source (GetAvailabilitySource | Unset):  Default: GetAvailabilitySource.STORED.
        room_level (bool | Unset):  Default: True.
        include (GetAvailabilityInclude | Unset):
        channel (GetAvailabilityChannel | Unset):
        vrbo_listing_number (str | Unset):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error
     """


    return sync_detailed(
        property_id=property_id,
client=client,
from_=from_,
to=to,
number_of_days=number_of_days,
source=source,
room_level=room_level,
include=include,
channel=channel,
vrbo_listing_number=vrbo_listing_number,
hotel_id=hotel_id,

    ).parsed

async def asyncio_detailed(
    property_id: int,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: GetAvailabilitySource | Unset = GetAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: GetAvailabilityInclude | Unset = UNSET,
    channel: GetAvailabilityChannel | Unset = UNSET,
    vrbo_listing_number: str | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> Response[ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error]:
    """ Get property availability

     Channel-agnostic day-by-day availability calendar for a property over a date window. Returns a thin
    per-date shape — `{ date, available, price, minNights, availableUnits }` — projected from the
    property calendar. `availableUnits` is 1 or 0 for a single home, and the units left for a listing
    with units (a Mews or Cloudbeds room type, a Guesty multi-unit listing). On such a listing each day
    also carries `units: [{ id, available }]` — which unit is free that night, with the ids of the
    listing's `units[]` and a reservation's `unit`.

    The `from` and `to` query params are **required** (ISO `YYYY-MM-DD`, inclusive) — omitting or
    malforming either returns 422. The window is capped at 366 days; longer ranges are truncated to the
    first 366 days.

    **`days` contains only the dates we actually hold calendar data for.** Requested dates with no
    calendar row are listed in `coverage.missingDates` — their availability is unknown. Never treat a
    missing date as bookable: this endpoint deliberately does not synthesise availability, because a
    fabricated open date can be double-booked. A property with no calendar still returns a real 200
    (`days: []`, every date in `coverage.missingDates`), never a 404 — 404 means the property id does
    not exist or belongs to a different workspace.

    Each day carries availability, units left, price, min-nights, `maxNights`, `closedToArrival`,
    `closedToDeparture`, `availabilityType` (`available`, `booked` or `blocked`), the night's `notes`
    and `fullStayRequired`. `price` is the rate the night sells at: for a property on Airbnb, the price
    Airbnb charges for it — the night's own price when it has one, otherwise the listing's weekend price
    on Friday and Saturday nights, otherwise its base price. The response also carries `storedWindow`
    (the first and last date Repull holds for the property) and, for a property on Airbnb,
    `dataFreshness` (when its Airbnb calendar was last synced; `stale: true` with `reason: never_synced`
    and `lastSyncedAt: null` when the listing's calendar was never imported from Airbnb, for example
    because it was connected while unlisted). That is everything the Airbnb channel read (`GET
    /v1/channels/airbnb/listings/{id}/availability`) returned with dates, from the same rows. To
    **write** calendar values — price, availability, minimum and maximum stay, closed to arrival and
    closed to departure — use `PUT /v1/availability/{propertyId}` (or `PATCH /v1/availability/batch`),
    which updates the property calendar and pushes to its connected channels; channel-only settings stay
    on the channel routes.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **`source=channel`** reads Booking.com live for the listing's room instead of the stored calendar —
    the read `GET /v1/channels/booking/availability` makes: one Booking.com call for up to 31 days, and
    for a longer window (up to 366 days) consecutive 31-day calls merged into one calendar, since
    Booking.com answers at most 31 days per read. Each day keeps the fields above and adds
    `roomsToSell`, `booked` and `rates`: per rate plan `ratePlanId` (`booking:<id>`), `price`,
    `occupancyPrices`, `closed`, `minNights`, `maxNights`, `minNightsArrival`, `maxNightsArrival`,
    `closedToArrival`, `closedToDeparture`, `booked`. The read is room level by default;
    `room_level=false` asks Booking.com per rate plan. `include=channel_data` adds Booking.com's answer
    as it came. A listing whose Booking.com room is not mapped answers `422
    channel_source_not_available`, naming `POST /v1/channels/booking/listings/map`. For several listings
    (a whole Booking.com property in one Booking.com call per 31 days) use `GET
    /v1/availability?listing_ids=…`.

    On a **Vrbo** listing `source=channel` reads Vrbo's calendar live — the read `GET
    /v1/channels/vrbo/listings/{id}/availability` makes, one Vrbo read for the window: each day has the
    fields above (`maxNights` is always `null`, Vrbo has none) plus `availabilityType`, `blockedBy`
    (`reservation`, `block`, `ical`) and `reservationRef`. When Vrbo does not return the bookings and
    blocks, `available` is `null` and `warning` says so. `include=channel_data` adds Vrbo's answer. A
    listing on Booking.com and Vrbo needs `channel=booking` or `channel=vrbo` (`422 ambiguous_channel`).

    Args:
        property_id (int):
        from_ (datetime.date):
        to (datetime.date):
        number_of_days (int | Unset):
        source (GetAvailabilitySource | Unset):  Default: GetAvailabilitySource.STORED.
        room_level (bool | Unset):  Default: True.
        include (GetAvailabilityInclude | Unset):
        channel (GetAvailabilityChannel | Unset):
        vrbo_listing_number (str | Unset):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
from_=from_,
to=to,
number_of_days=number_of_days,
source=source,
room_level=room_level,
include=include,
channel=channel,
vrbo_listing_number=vrbo_listing_number,
hotel_id=hotel_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    property_id: int,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date,
    to: datetime.date,
    number_of_days: int | Unset = UNSET,
    source: GetAvailabilitySource | Unset = GetAvailabilitySource.STORED,
    room_level: bool | Unset = True,
    include: GetAvailabilityInclude | Unset = UNSET,
    channel: GetAvailabilityChannel | Unset = UNSET,
    vrbo_listing_number: str | Unset = UNSET,
    hotel_id: str | Unset = UNSET,

) -> ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error | None:
    """ Get property availability

     Channel-agnostic day-by-day availability calendar for a property over a date window. Returns a thin
    per-date shape — `{ date, available, price, minNights, availableUnits }` — projected from the
    property calendar. `availableUnits` is 1 or 0 for a single home, and the units left for a listing
    with units (a Mews or Cloudbeds room type, a Guesty multi-unit listing). On such a listing each day
    also carries `units: [{ id, available }]` — which unit is free that night, with the ids of the
    listing's `units[]` and a reservation's `unit`.

    The `from` and `to` query params are **required** (ISO `YYYY-MM-DD`, inclusive) — omitting or
    malforming either returns 422. The window is capped at 366 days; longer ranges are truncated to the
    first 366 days.

    **`days` contains only the dates we actually hold calendar data for.** Requested dates with no
    calendar row are listed in `coverage.missingDates` — their availability is unknown. Never treat a
    missing date as bookable: this endpoint deliberately does not synthesise availability, because a
    fabricated open date can be double-booked. A property with no calendar still returns a real 200
    (`days: []`, every date in `coverage.missingDates`), never a 404 — 404 means the property id does
    not exist or belongs to a different workspace.

    Each day carries availability, units left, price, min-nights, `maxNights`, `closedToArrival`,
    `closedToDeparture`, `availabilityType` (`available`, `booked` or `blocked`), the night's `notes`
    and `fullStayRequired`. `price` is the rate the night sells at: for a property on Airbnb, the price
    Airbnb charges for it — the night's own price when it has one, otherwise the listing's weekend price
    on Friday and Saturday nights, otherwise its base price. The response also carries `storedWindow`
    (the first and last date Repull holds for the property) and, for a property on Airbnb,
    `dataFreshness` (when its Airbnb calendar was last synced; `stale: true` with `reason: never_synced`
    and `lastSyncedAt: null` when the listing's calendar was never imported from Airbnb, for example
    because it was connected while unlisted). That is everything the Airbnb channel read (`GET
    /v1/channels/airbnb/listings/{id}/availability`) returned with dates, from the same rows. To
    **write** calendar values — price, availability, minimum and maximum stay, closed to arrival and
    closed to departure — use `PUT /v1/availability/{propertyId}` (or `PATCH /v1/availability/batch`),
    which updates the property calendar and pushes to its connected channels; channel-only settings stay
    on the channel routes.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **`source=channel`** reads Booking.com live for the listing's room instead of the stored calendar —
    the read `GET /v1/channels/booking/availability` makes: one Booking.com call for up to 31 days, and
    for a longer window (up to 366 days) consecutive 31-day calls merged into one calendar, since
    Booking.com answers at most 31 days per read. Each day keeps the fields above and adds
    `roomsToSell`, `booked` and `rates`: per rate plan `ratePlanId` (`booking:<id>`), `price`,
    `occupancyPrices`, `closed`, `minNights`, `maxNights`, `minNightsArrival`, `maxNightsArrival`,
    `closedToArrival`, `closedToDeparture`, `booked`. The read is room level by default;
    `room_level=false` asks Booking.com per rate plan. `include=channel_data` adds Booking.com's answer
    as it came. A listing whose Booking.com room is not mapped answers `422
    channel_source_not_available`, naming `POST /v1/channels/booking/listings/map`. For several listings
    (a whole Booking.com property in one Booking.com call per 31 days) use `GET
    /v1/availability?listing_ids=…`.

    On a **Vrbo** listing `source=channel` reads Vrbo's calendar live — the read `GET
    /v1/channels/vrbo/listings/{id}/availability` makes, one Vrbo read for the window: each day has the
    fields above (`maxNights` is always `null`, Vrbo has none) plus `availabilityType`, `blockedBy`
    (`reservation`, `block`, `ical`) and `reservationRef`. When Vrbo does not return the bookings and
    blocks, `available` is `null` and `warning` says so. `include=channel_data` adds Vrbo's answer. A
    listing on Booking.com and Vrbo needs `channel=booking` or `channel=vrbo` (`422 ambiguous_channel`).

    Args:
        property_id (int):
        from_ (datetime.date):
        to (datetime.date):
        number_of_days (int | Unset):
        source (GetAvailabilitySource | Unset):  Default: GetAvailabilitySource.STORED.
        room_level (bool | Unset):  Default: True.
        include (GetAvailabilityInclude | Unset):
        channel (GetAvailabilityChannel | Unset):
        vrbo_listing_number (str | Unset):
        hotel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelAvailability | PropertyAvailability | VrboChannelAvailability | Error
     """


    return (await asyncio_detailed(
        property_id=property_id,
client=client,
from_=from_,
to=to,
number_of_days=number_of_days,
source=source,
room_level=room_level,
include=include,
channel=channel,
vrbo_listing_number=vrbo_listing_number,
hotel_id=hotel_id,

    )).parsed
