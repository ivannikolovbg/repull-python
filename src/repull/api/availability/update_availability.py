from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.availability_operations_write import AvailabilityOperationsWrite
from ...models.availability_write_request import AvailabilityWriteRequest
from ...models.availability_write_result import AvailabilityWriteResult
from ...models.channel_scoped_availability_write import ChannelScopedAvailabilityWrite
from ...models.error import Error
from ...models.rate_plan_availability_write_request import RatePlanAvailabilityWriteRequest
from ...models.rate_plan_availability_write_result import RatePlanAvailabilityWriteResult
from ...models.update_availability_airbnb_only_availability_write import UpdateAvailabilityAirbnbOnlyAvailabilityWrite
from ...models.update_availability_airbnb_only_availability_write_result import UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult
from ...models.vrbo_calendar_job_queued import VrboCalendarJobQueued
from ...models.vrbo_only_availability_write import VrboOnlyAvailabilityWrite
from typing import cast



def _get_kwargs(
    property_id: int,
    *,
    body: AvailabilityOperationsWrite | AvailabilityWriteRequest | ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/availability/{property_id}".format(property_id=quote(str(property_id), safe=""),),
    }

    
    if isinstance(body, AvailabilityWriteRequest):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, AvailabilityOperationsWrite):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, RatePlanAvailabilityWriteRequest):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, VrboOnlyAvailabilityWrite):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ChannelScopedAvailabilityWrite):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()



    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued | None:
    if response.status_code == 200:
        def _parse_response_200(data: object) -> AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = AvailabilityWriteResult.from_dict(data)



                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_1 = RatePlanAvailabilityWriteResult.from_dict(data)



                return response_200_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_airbnb_only_availability_write_result = UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult.from_dict(data)



            return response_200_airbnb_only_availability_write_result

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = VrboCalendarJobQueued.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued]:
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
    body: AvailabilityOperationsWrite | AvailabilityWriteRequest | ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> Response[AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued]:
    r""" Set prices, block or unblock dates

     Writes the calendar for one property and pushes it to its connected channels — one write path:
    Repull's calendar is written and Repull's calendar service sends the change to every channel (or the
    ones `channels` names). A write that only changed our copy would leave the OTA calendars stale and
    eventually double-book a guest.

    **One value set, or different values per night (`operations[]`).** The top-level fields apply to
    every date in `dates`. To give nights different values — a year of nightly prices, say — send
    `operations[]` in ONE call, on every channel: each operation has its own nights (`dates`, or
    `startDate` + `endDate`, inclusive) and its own `available`, `price`, `minNights`, `maxNights`,
    `closedToArrival`, `closedToDeparture`, `availableUnits`. `dates` entries may also be inclusive
    ranges (`2026-09-15:2026-09-20`). A night named by two operations takes the later one's values,
    field by field. Limits: at most 731 operations and 731 distinct nights per call (Airbnb refuses
    calendar writes spanning more); over either is `422 invalid_params` naming `operations` or `dates`,
    and nothing is written. With `operations`, every other field goes inside the operations (only
    `channels` stays at the top).

    **How far ahead: 1,095 days.** Repull keeps every listing's calendar up to today + 1,095 days, the
    same for every channel: a write is stored and pushed for the nights up to that day. Nights after it
    are not written: the answer counts only the nights written (`dates`; `data.nights` on a Vrbo-only
    write) and `warning` says how many were left out, on every answer shape. A write whose nights are
    all later is `422 invalid_params` on `dates` and nothing is written. Send those nights once they
    come within 1,095 days. A channel's own booking window (how far ahead guests may book) is set on the
    channel and is separate.

    **How each channel gets it.** Repull's calendar is written once and each connected channel gets ONE
    push for the whole write: Airbnb one calendar batch with every night's values; Booking.com up to 31
    nights per request, the requests sent in parallel; Vrbo one calendar job (`queued`); Expedia the
    room type's nights, recomputed from all its units and sent by its rates & availability push shortly
    after, consecutive nights with equal values as one range (`queued`) — this is the Expedia write that
    holds, since the listing calendar is what every later push sends. `synced.channels[]` reports each
    listing on each channel (`accepted`, `queued`, `failed` with the channel's reason, or `skipped` with
    why) and `operations` how many operations were applied. `closedToArrival` and `closedToDeparture`
    reach Airbnb, Booking.com, Vrbo and Expedia. `maxNights` reaches Airbnb and Booking.com; Vrbo and
    Expedia take no per-night maximum stay.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, on every channel, because a second guest
    could book it. Each such night is listed in `keptClosed` with the reservation, and `warning` is set;
    every other night is applied as asked. **Room types with several rooms are counted, not closed:** on
    a Booking.com room type that sells more than one room, `availableUnits` is the rooms to sell that
    night, and Repull sends at most the rooms left (the room count minus the bookings Repull holds for
    that night). A night with a booking therefore still takes a lower or equal count and is not listed
    in `keptClosed`; a higher count is sent as the rooms left. Channels without a room count for the
    listing (Vrbo, Airbnb without multi-unit) get the night open while at least one room is left. To
    release a booked night, cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope:
    \"repull\"` for a channel booking).

    **Limiting the push (`channels`).** `channels: [\"airbnb\", \"vrbo\", …]` sends the change to those
    channels only. Repull's calendar is still written, so the other channels get the new values on their
    next push. A `price` on such a write is the price those channels show (their markup is not added). A
    channel the listing is not on is refused before anything is written. Airbnb-only fields:
    `busySubtype` on a blocked night (`BLOCKED_BY_HOST`, the default, or `OUTSIDE_RESERVATION`),
    `notes`, and `minNights` / `maxNights` of -1 (back to the listing default, with `channels:
    [\"airbnb\"]` only); `availableUnits` on Airbnb multi-unit listings.

    **Airbnb only (`channels: [\"airbnb\"]`)** answers as Airbnb's calendar write did: `{ success,
    keptClosed }`. Airbnb refuses calendar writes on a listing with no pricing model set: on a Full
    access connection Repull then sets STANDARD (Airbnb's default per-night model) once and the write
    goes through, with `pricingModelSet: \"STANDARD\"` and a `warning`; when that is not possible the
    answer is `422 airbnb_pricing_model_required`, whose `fix` is the call that sets the model. This
    replaces `PUT /v1/channels/airbnb/listings/{id}/availability` with `type: \"calendar\"`, which is
    now an alias of it.

    **Vrbo only (`channels: [\"vrbo\"]`)** answers with the Vrbo calendar job: `202`, the `jobId` and a
    `Location` header (`GET /v1/availability/{propertyId}/jobs/{jobId}`). Fields: `available`, `price`,
    `minNights`, `closedToArrival`, `closedToDeparture`. This replaces `PUT
    /v1/channels/vrbo/listings/{id}/availability`, now an alias of it. Weekday prices and stay
    discounts: `PUT /v1/listings/{id}/base-rates`.

    **One Booking.com rate plan.** With `ratePlanId` (`booking:<id>`) the write goes to that rate plan
    on Booking.com only — the write `PUT /v1/channels/booking/availability` makes, with the same answer
    under `rates` and `availability`: `price` or `occupancyPrices`, `minNights`, `maxNights`,
    `minNightsArrival`, `maxNightsArrival`, the advance booking window `minAdvanceRes` / `maxAdvanceRes`
    (`\"2D\"`, `\"12H\"`, `\"1D6H\"`, at most `\"360D\"`; `\"0D\"` removes it), `closedToArrival`,
    `closedToDeparture`, `available` / `closed` (stop-sell), `availableUnits` (rooms to sell),
    `currency` and `verify` (read back, default `true`). Rate-plan and per-occupancy values are
    Booking.com's own, so Repull's calendar is not changed by it. `occupancyPrices`, `minNightsArrival`,
    `maxNightsArrival`, `closed`, `currency` and `verify` need `ratePlanId`. A listing whose Booking.com
    room is not mapped answers `422 booking_room_not_mapped`, naming `POST
    /v1/channels/booking/listings/map`. Many listings and rate plans in one call: `PATCH
    /v1/availability/batch` with `items[]`. Occupancy rules (derived pricing) are on `PATCH
    /v1/listings/{id}/rate-plans/{ratePlanId}` (`occupancyRules`).

    **One Expedia rate plan.** With `ratePlanId: \"expedia:<id>\"` (a plan of the listing's Expedia room
    type, from `GET /v1/listings/{id}/rate-plans`) the write goes to that plan in Partner Central only
    and is read back: `occupancyPrices` — a rate per guest count, from 1 to the room type's maximum — on
    a property that prices by occupancy (`pricingModel: occupancy_based` on the plan), or `price` on one
    that prices per day (`per_day`); plus `minNights` / `maxNights` (1–28), `closedToArrival`,
    `closedToDeparture` and `closed` / `available`. `occupancyPrices` on a per-day property, or `price`
    on an occupancy-based one, is `422 pricing_model_not_supported`, naming the property's
    `pricingModel` and how to switch. `availableUnits` (the room type's units come from the listing
    calendar), arrival-based stays, advance windows and `currency` are not Expedia rate-plan values
    (`422`). The answer has `applied` (`verified`, `mismatch` with the nights in `mismatches`,
    `partial`, `rejected`) and each range sent. Repull's calendar is not changed, so while the
    property's rates & availability sync is on the next push of those nights sends the calendar's values
    (`warning`).

    Args:
        property_id (int):
        body (AvailabilityOperationsWrite | AvailabilityWriteRequest |
            ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest |
            UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    property_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: AvailabilityOperationsWrite | AvailabilityWriteRequest | ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued | None:
    r""" Set prices, block or unblock dates

     Writes the calendar for one property and pushes it to its connected channels — one write path:
    Repull's calendar is written and Repull's calendar service sends the change to every channel (or the
    ones `channels` names). A write that only changed our copy would leave the OTA calendars stale and
    eventually double-book a guest.

    **One value set, or different values per night (`operations[]`).** The top-level fields apply to
    every date in `dates`. To give nights different values — a year of nightly prices, say — send
    `operations[]` in ONE call, on every channel: each operation has its own nights (`dates`, or
    `startDate` + `endDate`, inclusive) and its own `available`, `price`, `minNights`, `maxNights`,
    `closedToArrival`, `closedToDeparture`, `availableUnits`. `dates` entries may also be inclusive
    ranges (`2026-09-15:2026-09-20`). A night named by two operations takes the later one's values,
    field by field. Limits: at most 731 operations and 731 distinct nights per call (Airbnb refuses
    calendar writes spanning more); over either is `422 invalid_params` naming `operations` or `dates`,
    and nothing is written. With `operations`, every other field goes inside the operations (only
    `channels` stays at the top).

    **How far ahead: 1,095 days.** Repull keeps every listing's calendar up to today + 1,095 days, the
    same for every channel: a write is stored and pushed for the nights up to that day. Nights after it
    are not written: the answer counts only the nights written (`dates`; `data.nights` on a Vrbo-only
    write) and `warning` says how many were left out, on every answer shape. A write whose nights are
    all later is `422 invalid_params` on `dates` and nothing is written. Send those nights once they
    come within 1,095 days. A channel's own booking window (how far ahead guests may book) is set on the
    channel and is separate.

    **How each channel gets it.** Repull's calendar is written once and each connected channel gets ONE
    push for the whole write: Airbnb one calendar batch with every night's values; Booking.com up to 31
    nights per request, the requests sent in parallel; Vrbo one calendar job (`queued`); Expedia the
    room type's nights, recomputed from all its units and sent by its rates & availability push shortly
    after, consecutive nights with equal values as one range (`queued`) — this is the Expedia write that
    holds, since the listing calendar is what every later push sends. `synced.channels[]` reports each
    listing on each channel (`accepted`, `queued`, `failed` with the channel's reason, or `skipped` with
    why) and `operations` how many operations were applied. `closedToArrival` and `closedToDeparture`
    reach Airbnb, Booking.com, Vrbo and Expedia. `maxNights` reaches Airbnb and Booking.com; Vrbo and
    Expedia take no per-night maximum stay.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, on every channel, because a second guest
    could book it. Each such night is listed in `keptClosed` with the reservation, and `warning` is set;
    every other night is applied as asked. **Room types with several rooms are counted, not closed:** on
    a Booking.com room type that sells more than one room, `availableUnits` is the rooms to sell that
    night, and Repull sends at most the rooms left (the room count minus the bookings Repull holds for
    that night). A night with a booking therefore still takes a lower or equal count and is not listed
    in `keptClosed`; a higher count is sent as the rooms left. Channels without a room count for the
    listing (Vrbo, Airbnb without multi-unit) get the night open while at least one room is left. To
    release a booked night, cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope:
    \"repull\"` for a channel booking).

    **Limiting the push (`channels`).** `channels: [\"airbnb\", \"vrbo\", …]` sends the change to those
    channels only. Repull's calendar is still written, so the other channels get the new values on their
    next push. A `price` on such a write is the price those channels show (their markup is not added). A
    channel the listing is not on is refused before anything is written. Airbnb-only fields:
    `busySubtype` on a blocked night (`BLOCKED_BY_HOST`, the default, or `OUTSIDE_RESERVATION`),
    `notes`, and `minNights` / `maxNights` of -1 (back to the listing default, with `channels:
    [\"airbnb\"]` only); `availableUnits` on Airbnb multi-unit listings.

    **Airbnb only (`channels: [\"airbnb\"]`)** answers as Airbnb's calendar write did: `{ success,
    keptClosed }`. Airbnb refuses calendar writes on a listing with no pricing model set: on a Full
    access connection Repull then sets STANDARD (Airbnb's default per-night model) once and the write
    goes through, with `pricingModelSet: \"STANDARD\"` and a `warning`; when that is not possible the
    answer is `422 airbnb_pricing_model_required`, whose `fix` is the call that sets the model. This
    replaces `PUT /v1/channels/airbnb/listings/{id}/availability` with `type: \"calendar\"`, which is
    now an alias of it.

    **Vrbo only (`channels: [\"vrbo\"]`)** answers with the Vrbo calendar job: `202`, the `jobId` and a
    `Location` header (`GET /v1/availability/{propertyId}/jobs/{jobId}`). Fields: `available`, `price`,
    `minNights`, `closedToArrival`, `closedToDeparture`. This replaces `PUT
    /v1/channels/vrbo/listings/{id}/availability`, now an alias of it. Weekday prices and stay
    discounts: `PUT /v1/listings/{id}/base-rates`.

    **One Booking.com rate plan.** With `ratePlanId` (`booking:<id>`) the write goes to that rate plan
    on Booking.com only — the write `PUT /v1/channels/booking/availability` makes, with the same answer
    under `rates` and `availability`: `price` or `occupancyPrices`, `minNights`, `maxNights`,
    `minNightsArrival`, `maxNightsArrival`, the advance booking window `minAdvanceRes` / `maxAdvanceRes`
    (`\"2D\"`, `\"12H\"`, `\"1D6H\"`, at most `\"360D\"`; `\"0D\"` removes it), `closedToArrival`,
    `closedToDeparture`, `available` / `closed` (stop-sell), `availableUnits` (rooms to sell),
    `currency` and `verify` (read back, default `true`). Rate-plan and per-occupancy values are
    Booking.com's own, so Repull's calendar is not changed by it. `occupancyPrices`, `minNightsArrival`,
    `maxNightsArrival`, `closed`, `currency` and `verify` need `ratePlanId`. A listing whose Booking.com
    room is not mapped answers `422 booking_room_not_mapped`, naming `POST
    /v1/channels/booking/listings/map`. Many listings and rate plans in one call: `PATCH
    /v1/availability/batch` with `items[]`. Occupancy rules (derived pricing) are on `PATCH
    /v1/listings/{id}/rate-plans/{ratePlanId}` (`occupancyRules`).

    **One Expedia rate plan.** With `ratePlanId: \"expedia:<id>\"` (a plan of the listing's Expedia room
    type, from `GET /v1/listings/{id}/rate-plans`) the write goes to that plan in Partner Central only
    and is read back: `occupancyPrices` — a rate per guest count, from 1 to the room type's maximum — on
    a property that prices by occupancy (`pricingModel: occupancy_based` on the plan), or `price` on one
    that prices per day (`per_day`); plus `minNights` / `maxNights` (1–28), `closedToArrival`,
    `closedToDeparture` and `closed` / `available`. `occupancyPrices` on a per-day property, or `price`
    on an occupancy-based one, is `422 pricing_model_not_supported`, naming the property's
    `pricingModel` and how to switch. `availableUnits` (the room type's units come from the listing
    calendar), arrival-based stays, advance windows and `currency` are not Expedia rate-plan values
    (`422`). The answer has `applied` (`verified`, `mismatch` with the nights in `mismatches`,
    `partial`, `rejected`) and each range sent. Repull's calendar is not changed, so while the
    property's rates & availability sync is on the next push of those nights sends the calendar's values
    (`warning`).

    Args:
        property_id (int):
        body (AvailabilityOperationsWrite | AvailabilityWriteRequest |
            ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest |
            UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued
     """


    return sync_detailed(
        property_id=property_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    property_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: AvailabilityOperationsWrite | AvailabilityWriteRequest | ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> Response[AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued]:
    r""" Set prices, block or unblock dates

     Writes the calendar for one property and pushes it to its connected channels — one write path:
    Repull's calendar is written and Repull's calendar service sends the change to every channel (or the
    ones `channels` names). A write that only changed our copy would leave the OTA calendars stale and
    eventually double-book a guest.

    **One value set, or different values per night (`operations[]`).** The top-level fields apply to
    every date in `dates`. To give nights different values — a year of nightly prices, say — send
    `operations[]` in ONE call, on every channel: each operation has its own nights (`dates`, or
    `startDate` + `endDate`, inclusive) and its own `available`, `price`, `minNights`, `maxNights`,
    `closedToArrival`, `closedToDeparture`, `availableUnits`. `dates` entries may also be inclusive
    ranges (`2026-09-15:2026-09-20`). A night named by two operations takes the later one's values,
    field by field. Limits: at most 731 operations and 731 distinct nights per call (Airbnb refuses
    calendar writes spanning more); over either is `422 invalid_params` naming `operations` or `dates`,
    and nothing is written. With `operations`, every other field goes inside the operations (only
    `channels` stays at the top).

    **How far ahead: 1,095 days.** Repull keeps every listing's calendar up to today + 1,095 days, the
    same for every channel: a write is stored and pushed for the nights up to that day. Nights after it
    are not written: the answer counts only the nights written (`dates`; `data.nights` on a Vrbo-only
    write) and `warning` says how many were left out, on every answer shape. A write whose nights are
    all later is `422 invalid_params` on `dates` and nothing is written. Send those nights once they
    come within 1,095 days. A channel's own booking window (how far ahead guests may book) is set on the
    channel and is separate.

    **How each channel gets it.** Repull's calendar is written once and each connected channel gets ONE
    push for the whole write: Airbnb one calendar batch with every night's values; Booking.com up to 31
    nights per request, the requests sent in parallel; Vrbo one calendar job (`queued`); Expedia the
    room type's nights, recomputed from all its units and sent by its rates & availability push shortly
    after, consecutive nights with equal values as one range (`queued`) — this is the Expedia write that
    holds, since the listing calendar is what every later push sends. `synced.channels[]` reports each
    listing on each channel (`accepted`, `queued`, `failed` with the channel's reason, or `skipped` with
    why) and `operations` how many operations were applied. `closedToArrival` and `closedToDeparture`
    reach Airbnb, Booking.com, Vrbo and Expedia. `maxNights` reaches Airbnb and Booking.com; Vrbo and
    Expedia take no per-night maximum stay.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, on every channel, because a second guest
    could book it. Each such night is listed in `keptClosed` with the reservation, and `warning` is set;
    every other night is applied as asked. **Room types with several rooms are counted, not closed:** on
    a Booking.com room type that sells more than one room, `availableUnits` is the rooms to sell that
    night, and Repull sends at most the rooms left (the room count minus the bookings Repull holds for
    that night). A night with a booking therefore still takes a lower or equal count and is not listed
    in `keptClosed`; a higher count is sent as the rooms left. Channels without a room count for the
    listing (Vrbo, Airbnb without multi-unit) get the night open while at least one room is left. To
    release a booked night, cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope:
    \"repull\"` for a channel booking).

    **Limiting the push (`channels`).** `channels: [\"airbnb\", \"vrbo\", …]` sends the change to those
    channels only. Repull's calendar is still written, so the other channels get the new values on their
    next push. A `price` on such a write is the price those channels show (their markup is not added). A
    channel the listing is not on is refused before anything is written. Airbnb-only fields:
    `busySubtype` on a blocked night (`BLOCKED_BY_HOST`, the default, or `OUTSIDE_RESERVATION`),
    `notes`, and `minNights` / `maxNights` of -1 (back to the listing default, with `channels:
    [\"airbnb\"]` only); `availableUnits` on Airbnb multi-unit listings.

    **Airbnb only (`channels: [\"airbnb\"]`)** answers as Airbnb's calendar write did: `{ success,
    keptClosed }`. Airbnb refuses calendar writes on a listing with no pricing model set: on a Full
    access connection Repull then sets STANDARD (Airbnb's default per-night model) once and the write
    goes through, with `pricingModelSet: \"STANDARD\"` and a `warning`; when that is not possible the
    answer is `422 airbnb_pricing_model_required`, whose `fix` is the call that sets the model. This
    replaces `PUT /v1/channels/airbnb/listings/{id}/availability` with `type: \"calendar\"`, which is
    now an alias of it.

    **Vrbo only (`channels: [\"vrbo\"]`)** answers with the Vrbo calendar job: `202`, the `jobId` and a
    `Location` header (`GET /v1/availability/{propertyId}/jobs/{jobId}`). Fields: `available`, `price`,
    `minNights`, `closedToArrival`, `closedToDeparture`. This replaces `PUT
    /v1/channels/vrbo/listings/{id}/availability`, now an alias of it. Weekday prices and stay
    discounts: `PUT /v1/listings/{id}/base-rates`.

    **One Booking.com rate plan.** With `ratePlanId` (`booking:<id>`) the write goes to that rate plan
    on Booking.com only — the write `PUT /v1/channels/booking/availability` makes, with the same answer
    under `rates` and `availability`: `price` or `occupancyPrices`, `minNights`, `maxNights`,
    `minNightsArrival`, `maxNightsArrival`, the advance booking window `minAdvanceRes` / `maxAdvanceRes`
    (`\"2D\"`, `\"12H\"`, `\"1D6H\"`, at most `\"360D\"`; `\"0D\"` removes it), `closedToArrival`,
    `closedToDeparture`, `available` / `closed` (stop-sell), `availableUnits` (rooms to sell),
    `currency` and `verify` (read back, default `true`). Rate-plan and per-occupancy values are
    Booking.com's own, so Repull's calendar is not changed by it. `occupancyPrices`, `minNightsArrival`,
    `maxNightsArrival`, `closed`, `currency` and `verify` need `ratePlanId`. A listing whose Booking.com
    room is not mapped answers `422 booking_room_not_mapped`, naming `POST
    /v1/channels/booking/listings/map`. Many listings and rate plans in one call: `PATCH
    /v1/availability/batch` with `items[]`. Occupancy rules (derived pricing) are on `PATCH
    /v1/listings/{id}/rate-plans/{ratePlanId}` (`occupancyRules`).

    **One Expedia rate plan.** With `ratePlanId: \"expedia:<id>\"` (a plan of the listing's Expedia room
    type, from `GET /v1/listings/{id}/rate-plans`) the write goes to that plan in Partner Central only
    and is read back: `occupancyPrices` — a rate per guest count, from 1 to the room type's maximum — on
    a property that prices by occupancy (`pricingModel: occupancy_based` on the plan), or `price` on one
    that prices per day (`per_day`); plus `minNights` / `maxNights` (1–28), `closedToArrival`,
    `closedToDeparture` and `closed` / `available`. `occupancyPrices` on a per-day property, or `price`
    on an occupancy-based one, is `422 pricing_model_not_supported`, naming the property's
    `pricingModel` and how to switch. `availableUnits` (the room type's units come from the listing
    calendar), arrival-based stays, advance windows and `currency` are not Expedia rate-plan values
    (`422`). The answer has `applied` (`verified`, `mismatch` with the nights in `mismatches`,
    `partial`, `rejected`) and each range sent. Repull's calendar is not changed, so while the
    property's rates & availability sync is on the next push of those nights sends the calendar's values
    (`warning`).

    Args:
        property_id (int):
        body (AvailabilityOperationsWrite | AvailabilityWriteRequest |
            ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest |
            UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    property_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: AvailabilityOperationsWrite | AvailabilityWriteRequest | ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued | None:
    r""" Set prices, block or unblock dates

     Writes the calendar for one property and pushes it to its connected channels — one write path:
    Repull's calendar is written and Repull's calendar service sends the change to every channel (or the
    ones `channels` names). A write that only changed our copy would leave the OTA calendars stale and
    eventually double-book a guest.

    **One value set, or different values per night (`operations[]`).** The top-level fields apply to
    every date in `dates`. To give nights different values — a year of nightly prices, say — send
    `operations[]` in ONE call, on every channel: each operation has its own nights (`dates`, or
    `startDate` + `endDate`, inclusive) and its own `available`, `price`, `minNights`, `maxNights`,
    `closedToArrival`, `closedToDeparture`, `availableUnits`. `dates` entries may also be inclusive
    ranges (`2026-09-15:2026-09-20`). A night named by two operations takes the later one's values,
    field by field. Limits: at most 731 operations and 731 distinct nights per call (Airbnb refuses
    calendar writes spanning more); over either is `422 invalid_params` naming `operations` or `dates`,
    and nothing is written. With `operations`, every other field goes inside the operations (only
    `channels` stays at the top).

    **How far ahead: 1,095 days.** Repull keeps every listing's calendar up to today + 1,095 days, the
    same for every channel: a write is stored and pushed for the nights up to that day. Nights after it
    are not written: the answer counts only the nights written (`dates`; `data.nights` on a Vrbo-only
    write) and `warning` says how many were left out, on every answer shape. A write whose nights are
    all later is `422 invalid_params` on `dates` and nothing is written. Send those nights once they
    come within 1,095 days. A channel's own booking window (how far ahead guests may book) is set on the
    channel and is separate.

    **How each channel gets it.** Repull's calendar is written once and each connected channel gets ONE
    push for the whole write: Airbnb one calendar batch with every night's values; Booking.com up to 31
    nights per request, the requests sent in parallel; Vrbo one calendar job (`queued`); Expedia the
    room type's nights, recomputed from all its units and sent by its rates & availability push shortly
    after, consecutive nights with equal values as one range (`queued`) — this is the Expedia write that
    holds, since the listing calendar is what every later push sends. `synced.channels[]` reports each
    listing on each channel (`accepted`, `queued`, `failed` with the channel's reason, or `skipped` with
    why) and `operations` how many operations were applied. `closedToArrival` and `closedToDeparture`
    reach Airbnb, Booking.com, Vrbo and Expedia. `maxNights` reaches Airbnb and Booking.com; Vrbo and
    Expedia take no per-night maximum stay.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, on every channel, because a second guest
    could book it. Each such night is listed in `keptClosed` with the reservation, and `warning` is set;
    every other night is applied as asked. **Room types with several rooms are counted, not closed:** on
    a Booking.com room type that sells more than one room, `availableUnits` is the rooms to sell that
    night, and Repull sends at most the rooms left (the room count minus the bookings Repull holds for
    that night). A night with a booking therefore still takes a lower or equal count and is not listed
    in `keptClosed`; a higher count is sent as the rooms left. Channels without a room count for the
    listing (Vrbo, Airbnb without multi-unit) get the night open while at least one room is left. To
    release a booked night, cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope:
    \"repull\"` for a channel booking).

    **Limiting the push (`channels`).** `channels: [\"airbnb\", \"vrbo\", …]` sends the change to those
    channels only. Repull's calendar is still written, so the other channels get the new values on their
    next push. A `price` on such a write is the price those channels show (their markup is not added). A
    channel the listing is not on is refused before anything is written. Airbnb-only fields:
    `busySubtype` on a blocked night (`BLOCKED_BY_HOST`, the default, or `OUTSIDE_RESERVATION`),
    `notes`, and `minNights` / `maxNights` of -1 (back to the listing default, with `channels:
    [\"airbnb\"]` only); `availableUnits` on Airbnb multi-unit listings.

    **Airbnb only (`channels: [\"airbnb\"]`)** answers as Airbnb's calendar write did: `{ success,
    keptClosed }`. Airbnb refuses calendar writes on a listing with no pricing model set: on a Full
    access connection Repull then sets STANDARD (Airbnb's default per-night model) once and the write
    goes through, with `pricingModelSet: \"STANDARD\"` and a `warning`; when that is not possible the
    answer is `422 airbnb_pricing_model_required`, whose `fix` is the call that sets the model. This
    replaces `PUT /v1/channels/airbnb/listings/{id}/availability` with `type: \"calendar\"`, which is
    now an alias of it.

    **Vrbo only (`channels: [\"vrbo\"]`)** answers with the Vrbo calendar job: `202`, the `jobId` and a
    `Location` header (`GET /v1/availability/{propertyId}/jobs/{jobId}`). Fields: `available`, `price`,
    `minNights`, `closedToArrival`, `closedToDeparture`. This replaces `PUT
    /v1/channels/vrbo/listings/{id}/availability`, now an alias of it. Weekday prices and stay
    discounts: `PUT /v1/listings/{id}/base-rates`.

    **One Booking.com rate plan.** With `ratePlanId` (`booking:<id>`) the write goes to that rate plan
    on Booking.com only — the write `PUT /v1/channels/booking/availability` makes, with the same answer
    under `rates` and `availability`: `price` or `occupancyPrices`, `minNights`, `maxNights`,
    `minNightsArrival`, `maxNightsArrival`, the advance booking window `minAdvanceRes` / `maxAdvanceRes`
    (`\"2D\"`, `\"12H\"`, `\"1D6H\"`, at most `\"360D\"`; `\"0D\"` removes it), `closedToArrival`,
    `closedToDeparture`, `available` / `closed` (stop-sell), `availableUnits` (rooms to sell),
    `currency` and `verify` (read back, default `true`). Rate-plan and per-occupancy values are
    Booking.com's own, so Repull's calendar is not changed by it. `occupancyPrices`, `minNightsArrival`,
    `maxNightsArrival`, `closed`, `currency` and `verify` need `ratePlanId`. A listing whose Booking.com
    room is not mapped answers `422 booking_room_not_mapped`, naming `POST
    /v1/channels/booking/listings/map`. Many listings and rate plans in one call: `PATCH
    /v1/availability/batch` with `items[]`. Occupancy rules (derived pricing) are on `PATCH
    /v1/listings/{id}/rate-plans/{ratePlanId}` (`occupancyRules`).

    **One Expedia rate plan.** With `ratePlanId: \"expedia:<id>\"` (a plan of the listing's Expedia room
    type, from `GET /v1/listings/{id}/rate-plans`) the write goes to that plan in Partner Central only
    and is read back: `occupancyPrices` — a rate per guest count, from 1 to the room type's maximum — on
    a property that prices by occupancy (`pricingModel: occupancy_based` on the plan), or `price` on one
    that prices per day (`per_day`); plus `minNights` / `maxNights` (1–28), `closedToArrival`,
    `closedToDeparture` and `closed` / `available`. `occupancyPrices` on a per-day property, or `price`
    on an occupancy-based one, is `422 pricing_model_not_supported`, naming the property's
    `pricingModel` and how to switch. `availableUnits` (the room type's units come from the listing
    calendar), arrival-based stays, advance windows and `currency` are not Expedia rate-plan values
    (`422`). The answer has `applied` (`verified`, `mismatch` with the nights in `mismatches`,
    `partial`, `rejected`) and each range sent. Repull's calendar is not changed, so while the
    property's rates & availability sync is on the next push of those nights sends the calendar's values
    (`warning`).

    Args:
        property_id (int):
        body (AvailabilityOperationsWrite | AvailabilityWriteRequest |
            ChannelScopedAvailabilityWrite | RatePlanAvailabilityWriteRequest |
            UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued
     """


    return (await asyncio_detailed(
        property_id=property_id,
client=client,
body=body,

    )).parsed
