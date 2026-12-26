from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.availability_write_request import AvailabilityWriteRequest
from ...models.availability_write_result import AvailabilityWriteResult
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
    body: AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/availability/{property_id}".format(property_id=quote(str(property_id), safe=""),),
    }

    
    if isinstance(body, AvailabilityWriteRequest):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, RatePlanAvailabilityWriteRequest):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, VrboOnlyAvailabilityWrite):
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
    body: AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> Response[AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued]:
    r""" Set prices, block or unblock dates

     Writes the calendar for one property AND pushes to every connected channel whose sync is on, in the
    same step. A write that only changed our copy would leave the OTA calendars stale and eventually
    double-book a guest.

    The fields apply to every date in `dates`; to give nights different values, send one request per
    group of nights. `closedToArrival` and `closedToDeparture` reach Airbnb, Booking.com and Vrbo.
    `maxNights` reaches Airbnb and Booking.com; Vrbo has no per-date maximum stay.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, because a second guest could book it. Each
    such night is listed in `keptClosed` with the reservation, and `warning` is set; every other night
    is applied as asked. To release a booked night, cancel the reservation: `POST
    /v1/reservations/{id}/cancel` (with `scope: \"repull\"` for a channel booking).

    **Airbnb only (`channels: [\"airbnb\"]`).** Writes Airbnb's calendar without touching other
    channels, with everything Airbnb's calendar takes: date ranges (`startDate` + `endDate`, inclusive,
    or ranges inside `dates` as `2026-09-15:2026-09-20`), `busySubtype` on a blocked night
    (`BLOCKED_BY_HOST`, the default, or `OUTSIDE_RESERVATION`), `notes`, and several changes in one call
    (`operations[]`, each with its own dates). Fields per change: `available`, `price`, `minNights`,
    `maxNights` (-1 = back to the listing default), `closedToArrival`, `closedToDeparture`,
    `availableUnits` (Airbnb multi-unit listings). Repull's calendar is updated once Airbnb accepts; a
    night a reservation holds stays closed in Repull's calendar and is listed in `keptClosed`. Like any
    channel-only change, the next calendar push from Repull sends Repull's own values to Airbnb again.
    Airbnb refuses calendar writes on a listing with no pricing model set: on a Full access connection
    Repull then sets STANDARD (Airbnb's default per-night model), retries once, and answers with
    `pricingModelSet: \"STANDARD\"` and a `warning`; otherwise the answer is `422
    airbnb_pricing_model_required`, whose `fix` is the call that sets the model. This replaces `PUT
    /v1/channels/airbnb/listings/{id}/availability` with `type: \"calendar\"`.

    **One Booking.com rate plan.** With `ratePlanId` (`booking:<id>`) the write goes to that rate plan
    on Booking.com only — the write `PUT /v1/channels/booking/availability` makes, with the same answer
    under `rates` and `availability`: `price` or `occupancyPrices`, `minNights`, `maxNights`,
    `minNightsArrival`, `maxNightsArrival`, the advance booking window `minAdvanceRes` / `maxAdvanceRes`
    (`\"2D\"`, `\"12H\"`, `\"1D6H\"`, at most `\"360D\"`; `\"0D\"` removes it), `closedToArrival`,
    `closedToDeparture`, `available` / `closed` (stop-sell), `availableUnits` (rooms to sell),
    `currency` and `verify` (read back, default `true`). Repull's stored calendar is not changed by it.
    `occupancyPrices`, `minNightsArrival`, `maxNightsArrival`, `closed`, `currency` and `verify` need
    `ratePlanId`. A listing whose Booking.com room is not mapped answers `422 booking_room_not_mapped`,
    naming `POST /v1/channels/booking/listings/map`. Many listings and rate plans in one call: `PATCH
    /v1/availability/batch` with `items[]`. Occupancy rules (derived pricing) are on `PATCH
    /v1/listings/{id}/rate-plans/{ratePlanId}` (`occupancyRules`).

    **Vrbo only (`channels: [\"vrbo\"]`).** Queues the change on Vrbo alone — the write `PUT
    /v1/channels/vrbo/listings/{id}/availability` makes, with the same Vrbo calendar job: `operations[]`
    (or one change at the top level), each with `dates` or `startDate` + `endDate` and any of
    `available`, `price`, `minNights`, `closedToArrival`, `closedToDeparture`. Answers `202` with the
    `jobId` and a `Location` header: `GET /v1/availability/{propertyId}/jobs/{jobId}`. Repull's calendar
    is not changed, and its next push for those nights sends its own values again. Weekday prices and
    stay discounts: `PUT /v1/listings/{id}/base-rates`.

    Args:
        property_id (int):
        body (AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest |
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
    body: AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued | None:
    r""" Set prices, block or unblock dates

     Writes the calendar for one property AND pushes to every connected channel whose sync is on, in the
    same step. A write that only changed our copy would leave the OTA calendars stale and eventually
    double-book a guest.

    The fields apply to every date in `dates`; to give nights different values, send one request per
    group of nights. `closedToArrival` and `closedToDeparture` reach Airbnb, Booking.com and Vrbo.
    `maxNights` reaches Airbnb and Booking.com; Vrbo has no per-date maximum stay.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, because a second guest could book it. Each
    such night is listed in `keptClosed` with the reservation, and `warning` is set; every other night
    is applied as asked. To release a booked night, cancel the reservation: `POST
    /v1/reservations/{id}/cancel` (with `scope: \"repull\"` for a channel booking).

    **Airbnb only (`channels: [\"airbnb\"]`).** Writes Airbnb's calendar without touching other
    channels, with everything Airbnb's calendar takes: date ranges (`startDate` + `endDate`, inclusive,
    or ranges inside `dates` as `2026-09-15:2026-09-20`), `busySubtype` on a blocked night
    (`BLOCKED_BY_HOST`, the default, or `OUTSIDE_RESERVATION`), `notes`, and several changes in one call
    (`operations[]`, each with its own dates). Fields per change: `available`, `price`, `minNights`,
    `maxNights` (-1 = back to the listing default), `closedToArrival`, `closedToDeparture`,
    `availableUnits` (Airbnb multi-unit listings). Repull's calendar is updated once Airbnb accepts; a
    night a reservation holds stays closed in Repull's calendar and is listed in `keptClosed`. Like any
    channel-only change, the next calendar push from Repull sends Repull's own values to Airbnb again.
    Airbnb refuses calendar writes on a listing with no pricing model set: on a Full access connection
    Repull then sets STANDARD (Airbnb's default per-night model), retries once, and answers with
    `pricingModelSet: \"STANDARD\"` and a `warning`; otherwise the answer is `422
    airbnb_pricing_model_required`, whose `fix` is the call that sets the model. This replaces `PUT
    /v1/channels/airbnb/listings/{id}/availability` with `type: \"calendar\"`.

    **One Booking.com rate plan.** With `ratePlanId` (`booking:<id>`) the write goes to that rate plan
    on Booking.com only — the write `PUT /v1/channels/booking/availability` makes, with the same answer
    under `rates` and `availability`: `price` or `occupancyPrices`, `minNights`, `maxNights`,
    `minNightsArrival`, `maxNightsArrival`, the advance booking window `minAdvanceRes` / `maxAdvanceRes`
    (`\"2D\"`, `\"12H\"`, `\"1D6H\"`, at most `\"360D\"`; `\"0D\"` removes it), `closedToArrival`,
    `closedToDeparture`, `available` / `closed` (stop-sell), `availableUnits` (rooms to sell),
    `currency` and `verify` (read back, default `true`). Repull's stored calendar is not changed by it.
    `occupancyPrices`, `minNightsArrival`, `maxNightsArrival`, `closed`, `currency` and `verify` need
    `ratePlanId`. A listing whose Booking.com room is not mapped answers `422 booking_room_not_mapped`,
    naming `POST /v1/channels/booking/listings/map`. Many listings and rate plans in one call: `PATCH
    /v1/availability/batch` with `items[]`. Occupancy rules (derived pricing) are on `PATCH
    /v1/listings/{id}/rate-plans/{ratePlanId}` (`occupancyRules`).

    **Vrbo only (`channels: [\"vrbo\"]`).** Queues the change on Vrbo alone — the write `PUT
    /v1/channels/vrbo/listings/{id}/availability` makes, with the same Vrbo calendar job: `operations[]`
    (or one change at the top level), each with `dates` or `startDate` + `endDate` and any of
    `available`, `price`, `minNights`, `closedToArrival`, `closedToDeparture`. Answers `202` with the
    `jobId` and a `Location` header: `GET /v1/availability/{propertyId}/jobs/{jobId}`. Repull's calendar
    is not changed, and its next push for those nights sends its own values again. Weekday prices and
    stay discounts: `PUT /v1/listings/{id}/base-rates`.

    Args:
        property_id (int):
        body (AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest |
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
    body: AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> Response[AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued]:
    r""" Set prices, block or unblock dates

     Writes the calendar for one property AND pushes to every connected channel whose sync is on, in the
    same step. A write that only changed our copy would leave the OTA calendars stale and eventually
    double-book a guest.

    The fields apply to every date in `dates`; to give nights different values, send one request per
    group of nights. `closedToArrival` and `closedToDeparture` reach Airbnb, Booking.com and Vrbo.
    `maxNights` reaches Airbnb and Booking.com; Vrbo has no per-date maximum stay.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, because a second guest could book it. Each
    such night is listed in `keptClosed` with the reservation, and `warning` is set; every other night
    is applied as asked. To release a booked night, cancel the reservation: `POST
    /v1/reservations/{id}/cancel` (with `scope: \"repull\"` for a channel booking).

    **Airbnb only (`channels: [\"airbnb\"]`).** Writes Airbnb's calendar without touching other
    channels, with everything Airbnb's calendar takes: date ranges (`startDate` + `endDate`, inclusive,
    or ranges inside `dates` as `2026-09-15:2026-09-20`), `busySubtype` on a blocked night
    (`BLOCKED_BY_HOST`, the default, or `OUTSIDE_RESERVATION`), `notes`, and several changes in one call
    (`operations[]`, each with its own dates). Fields per change: `available`, `price`, `minNights`,
    `maxNights` (-1 = back to the listing default), `closedToArrival`, `closedToDeparture`,
    `availableUnits` (Airbnb multi-unit listings). Repull's calendar is updated once Airbnb accepts; a
    night a reservation holds stays closed in Repull's calendar and is listed in `keptClosed`. Like any
    channel-only change, the next calendar push from Repull sends Repull's own values to Airbnb again.
    Airbnb refuses calendar writes on a listing with no pricing model set: on a Full access connection
    Repull then sets STANDARD (Airbnb's default per-night model), retries once, and answers with
    `pricingModelSet: \"STANDARD\"` and a `warning`; otherwise the answer is `422
    airbnb_pricing_model_required`, whose `fix` is the call that sets the model. This replaces `PUT
    /v1/channels/airbnb/listings/{id}/availability` with `type: \"calendar\"`.

    **One Booking.com rate plan.** With `ratePlanId` (`booking:<id>`) the write goes to that rate plan
    on Booking.com only — the write `PUT /v1/channels/booking/availability` makes, with the same answer
    under `rates` and `availability`: `price` or `occupancyPrices`, `minNights`, `maxNights`,
    `minNightsArrival`, `maxNightsArrival`, the advance booking window `minAdvanceRes` / `maxAdvanceRes`
    (`\"2D\"`, `\"12H\"`, `\"1D6H\"`, at most `\"360D\"`; `\"0D\"` removes it), `closedToArrival`,
    `closedToDeparture`, `available` / `closed` (stop-sell), `availableUnits` (rooms to sell),
    `currency` and `verify` (read back, default `true`). Repull's stored calendar is not changed by it.
    `occupancyPrices`, `minNightsArrival`, `maxNightsArrival`, `closed`, `currency` and `verify` need
    `ratePlanId`. A listing whose Booking.com room is not mapped answers `422 booking_room_not_mapped`,
    naming `POST /v1/channels/booking/listings/map`. Many listings and rate plans in one call: `PATCH
    /v1/availability/batch` with `items[]`. Occupancy rules (derived pricing) are on `PATCH
    /v1/listings/{id}/rate-plans/{ratePlanId}` (`occupancyRules`).

    **Vrbo only (`channels: [\"vrbo\"]`).** Queues the change on Vrbo alone — the write `PUT
    /v1/channels/vrbo/listings/{id}/availability` makes, with the same Vrbo calendar job: `operations[]`
    (or one change at the top level), each with `dates` or `startDate` + `endDate` and any of
    `available`, `price`, `minNights`, `closedToArrival`, `closedToDeparture`. Answers `202` with the
    `jobId` and a `Location` header: `GET /v1/availability/{propertyId}/jobs/{jobId}`. Repull's calendar
    is not changed, and its next push for those nights sends its own values again. Weekday prices and
    stay discounts: `PUT /v1/listings/{id}/base-rates`.

    Args:
        property_id (int):
        body (AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest |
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
    body: AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest | UpdateAvailabilityAirbnbOnlyAvailabilityWrite | VrboOnlyAvailabilityWrite,

) -> AvailabilityWriteResult | RatePlanAvailabilityWriteResult | UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult | Error | VrboCalendarJobQueued | None:
    r""" Set prices, block or unblock dates

     Writes the calendar for one property AND pushes to every connected channel whose sync is on, in the
    same step. A write that only changed our copy would leave the OTA calendars stale and eventually
    double-book a guest.

    The fields apply to every date in `dates`; to give nights different values, send one request per
    group of nights. `closedToArrival` and `closedToDeparture` reach Airbnb, Booking.com and Vrbo.
    `maxNights` reaches Airbnb and Booking.com; Vrbo has no per-date maximum stay.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, because a second guest could book it. Each
    such night is listed in `keptClosed` with the reservation, and `warning` is set; every other night
    is applied as asked. To release a booked night, cancel the reservation: `POST
    /v1/reservations/{id}/cancel` (with `scope: \"repull\"` for a channel booking).

    **Airbnb only (`channels: [\"airbnb\"]`).** Writes Airbnb's calendar without touching other
    channels, with everything Airbnb's calendar takes: date ranges (`startDate` + `endDate`, inclusive,
    or ranges inside `dates` as `2026-09-15:2026-09-20`), `busySubtype` on a blocked night
    (`BLOCKED_BY_HOST`, the default, or `OUTSIDE_RESERVATION`), `notes`, and several changes in one call
    (`operations[]`, each with its own dates). Fields per change: `available`, `price`, `minNights`,
    `maxNights` (-1 = back to the listing default), `closedToArrival`, `closedToDeparture`,
    `availableUnits` (Airbnb multi-unit listings). Repull's calendar is updated once Airbnb accepts; a
    night a reservation holds stays closed in Repull's calendar and is listed in `keptClosed`. Like any
    channel-only change, the next calendar push from Repull sends Repull's own values to Airbnb again.
    Airbnb refuses calendar writes on a listing with no pricing model set: on a Full access connection
    Repull then sets STANDARD (Airbnb's default per-night model), retries once, and answers with
    `pricingModelSet: \"STANDARD\"` and a `warning`; otherwise the answer is `422
    airbnb_pricing_model_required`, whose `fix` is the call that sets the model. This replaces `PUT
    /v1/channels/airbnb/listings/{id}/availability` with `type: \"calendar\"`.

    **One Booking.com rate plan.** With `ratePlanId` (`booking:<id>`) the write goes to that rate plan
    on Booking.com only — the write `PUT /v1/channels/booking/availability` makes, with the same answer
    under `rates` and `availability`: `price` or `occupancyPrices`, `minNights`, `maxNights`,
    `minNightsArrival`, `maxNightsArrival`, the advance booking window `minAdvanceRes` / `maxAdvanceRes`
    (`\"2D\"`, `\"12H\"`, `\"1D6H\"`, at most `\"360D\"`; `\"0D\"` removes it), `closedToArrival`,
    `closedToDeparture`, `available` / `closed` (stop-sell), `availableUnits` (rooms to sell),
    `currency` and `verify` (read back, default `true`). Repull's stored calendar is not changed by it.
    `occupancyPrices`, `minNightsArrival`, `maxNightsArrival`, `closed`, `currency` and `verify` need
    `ratePlanId`. A listing whose Booking.com room is not mapped answers `422 booking_room_not_mapped`,
    naming `POST /v1/channels/booking/listings/map`. Many listings and rate plans in one call: `PATCH
    /v1/availability/batch` with `items[]`. Occupancy rules (derived pricing) are on `PATCH
    /v1/listings/{id}/rate-plans/{ratePlanId}` (`occupancyRules`).

    **Vrbo only (`channels: [\"vrbo\"]`).** Queues the change on Vrbo alone — the write `PUT
    /v1/channels/vrbo/listings/{id}/availability` makes, with the same Vrbo calendar job: `operations[]`
    (or one change at the top level), each with `dates` or `startDate` + `endDate` and any of
    `available`, `price`, `minNights`, `closedToArrival`, `closedToDeparture`. Answers `202` with the
    `jobId` and a `Location` header: `GET /v1/availability/{propertyId}/jobs/{jobId}`. Repull's calendar
    is not changed, and its next push for those nights sends its own values again. Weekday prices and
    stay discounts: `PUT /v1/listings/{id}/base-rates`.

    Args:
        property_id (int):
        body (AvailabilityWriteRequest | RatePlanAvailabilityWriteRequest |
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
