from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.availability_batch_write_request import AvailabilityBatchWriteRequest
from ...models.availability_write_result import AvailabilityWriteResult
from ...models.error import Error
from ...models.rate_plan_availability_batch_write_request import RatePlanAvailabilityBatchWriteRequest
from ...models.rate_plan_availability_batch_write_result import RatePlanAvailabilityBatchWriteResult
from typing import cast



def _get_kwargs(
    *,
    body: AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/availability/batch",
    }

    
    if isinstance(body, AvailabilityBatchWriteRequest):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()



    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error | None:
    if response.status_code == 200:
        def _parse_response_200(data: object) -> AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = AvailabilityWriteResult.from_dict(data)



                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_1 = RatePlanAvailabilityBatchWriteResult.from_dict(data)



            return response_200_type_1

        response_200 = _parse_response_200(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest,

) -> Response[AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error]:
    r""" Update availability across many properties

     Applies ONE write across up to 500 properties and pushes the result to their connected channels —
    the same write path as `PUT /v1/availability/{propertyId}`: one settings object, or `operations[]`
    with their own dates and values (at most 731 operations and 731 distinct nights; every property gets
    every operation), and optionally `channels` to limit the push (the calendar is written either way).
    `synced.channels[]` reports each property on each channel; `operations` says how many operations
    were applied.

    Ownership is checked before anything is written: a batch containing a property from another
    workspace is refused as a whole and names the offending ids, rather than being partially applied.

    **Booking.com rate plans, different values per listing: `items[]`.** Instead of `propertyIds`, send
    `items: [{ propertyId, ratePlanId, dates, … }]` — each item is the body of `PUT
    /v1/availability/{propertyId}` with `ratePlanId` — plus an optional top-level `verify`. Items are
    grouped by Booking.com property and each property gets ONE price write and ONE rooms-to-
    sell/restrictions write, the same Booking.com requests `PUT /v1/channels/booking/availability` sends
    for the same updates. Every item is checked and resolved before anything is sent; one bad item
    refuses the batch, named as `items[i]…`. The answer lists each item (`hotelId`, `roomId`, `applied`,
    and its positions in that property's `rates` / `availability` reports) and each property's reports
    under `hotels`.

    Returns `403 listing_inactive` naming every inactive listing when any listing in the request is
    inactive; nothing is written.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, because a second guest could book it. Each
    such night is listed in `keptClosed` with the reservation, and `warning` is set; every other night
    is applied as asked. **Room types with several rooms are counted, not closed:** on a Booking.com
    room type that sells more than one room, `availableUnits` is the rooms to sell that night, and
    Repull sends at most the rooms left (the room count minus the bookings Repull holds for that night).
    A night with a booking therefore still takes a lower or equal count and is not listed in
    `keptClosed`; a higher count is sent as the rooms left. Channels without a room count for the
    listing (Vrbo, Airbnb without multi-unit) get the night open while at least one room is left. To
    release a booked night, cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope:
    \"repull\"` for a channel booking).

    Args:
        body (AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest,

) -> AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error | None:
    r""" Update availability across many properties

     Applies ONE write across up to 500 properties and pushes the result to their connected channels —
    the same write path as `PUT /v1/availability/{propertyId}`: one settings object, or `operations[]`
    with their own dates and values (at most 731 operations and 731 distinct nights; every property gets
    every operation), and optionally `channels` to limit the push (the calendar is written either way).
    `synced.channels[]` reports each property on each channel; `operations` says how many operations
    were applied.

    Ownership is checked before anything is written: a batch containing a property from another
    workspace is refused as a whole and names the offending ids, rather than being partially applied.

    **Booking.com rate plans, different values per listing: `items[]`.** Instead of `propertyIds`, send
    `items: [{ propertyId, ratePlanId, dates, … }]` — each item is the body of `PUT
    /v1/availability/{propertyId}` with `ratePlanId` — plus an optional top-level `verify`. Items are
    grouped by Booking.com property and each property gets ONE price write and ONE rooms-to-
    sell/restrictions write, the same Booking.com requests `PUT /v1/channels/booking/availability` sends
    for the same updates. Every item is checked and resolved before anything is sent; one bad item
    refuses the batch, named as `items[i]…`. The answer lists each item (`hotelId`, `roomId`, `applied`,
    and its positions in that property's `rates` / `availability` reports) and each property's reports
    under `hotels`.

    Returns `403 listing_inactive` naming every inactive listing when any listing in the request is
    inactive; nothing is written.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, because a second guest could book it. Each
    such night is listed in `keptClosed` with the reservation, and `warning` is set; every other night
    is applied as asked. **Room types with several rooms are counted, not closed:** on a Booking.com
    room type that sells more than one room, `availableUnits` is the rooms to sell that night, and
    Repull sends at most the rooms left (the room count minus the bookings Repull holds for that night).
    A night with a booking therefore still takes a lower or equal count and is not listed in
    `keptClosed`; a higher count is sent as the rooms left. Channels without a room count for the
    listing (Vrbo, Airbnb without multi-unit) get the night open while at least one room is left. To
    release a booked night, cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope:
    \"repull\"` for a channel booking).

    Args:
        body (AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest,

) -> Response[AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error]:
    r""" Update availability across many properties

     Applies ONE write across up to 500 properties and pushes the result to their connected channels —
    the same write path as `PUT /v1/availability/{propertyId}`: one settings object, or `operations[]`
    with their own dates and values (at most 731 operations and 731 distinct nights; every property gets
    every operation), and optionally `channels` to limit the push (the calendar is written either way).
    `synced.channels[]` reports each property on each channel; `operations` says how many operations
    were applied.

    Ownership is checked before anything is written: a batch containing a property from another
    workspace is refused as a whole and names the offending ids, rather than being partially applied.

    **Booking.com rate plans, different values per listing: `items[]`.** Instead of `propertyIds`, send
    `items: [{ propertyId, ratePlanId, dates, … }]` — each item is the body of `PUT
    /v1/availability/{propertyId}` with `ratePlanId` — plus an optional top-level `verify`. Items are
    grouped by Booking.com property and each property gets ONE price write and ONE rooms-to-
    sell/restrictions write, the same Booking.com requests `PUT /v1/channels/booking/availability` sends
    for the same updates. Every item is checked and resolved before anything is sent; one bad item
    refuses the batch, named as `items[i]…`. The answer lists each item (`hotelId`, `roomId`, `applied`,
    and its positions in that property's `rates` / `availability` reports) and each property's reports
    under `hotels`.

    Returns `403 listing_inactive` naming every inactive listing when any listing in the request is
    inactive; nothing is written.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, because a second guest could book it. Each
    such night is listed in `keptClosed` with the reservation, and `warning` is set; every other night
    is applied as asked. **Room types with several rooms are counted, not closed:** on a Booking.com
    room type that sells more than one room, `availableUnits` is the rooms to sell that night, and
    Repull sends at most the rooms left (the room count minus the bookings Repull holds for that night).
    A night with a booking therefore still takes a lower or equal count and is not listed in
    `keptClosed`; a higher count is sent as the rooms left. Channels without a room count for the
    listing (Vrbo, Airbnb without multi-unit) get the night open while at least one room is left. To
    release a booked night, cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope:
    \"repull\"` for a channel booking).

    Args:
        body (AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest,

) -> AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error | None:
    r""" Update availability across many properties

     Applies ONE write across up to 500 properties and pushes the result to their connected channels —
    the same write path as `PUT /v1/availability/{propertyId}`: one settings object, or `operations[]`
    with their own dates and values (at most 731 operations and 731 distinct nights; every property gets
    every operation), and optionally `channels` to limit the push (the calendar is written either way).
    `synced.channels[]` reports each property on each channel; `operations` says how many operations
    were applied.

    Ownership is checked before anything is written: a batch containing a property from another
    workspace is refused as a whole and names the offending ids, rather than being partially applied.

    **Booking.com rate plans, different values per listing: `items[]`.** Instead of `propertyIds`, send
    `items: [{ propertyId, ratePlanId, dates, … }]` — each item is the body of `PUT
    /v1/availability/{propertyId}` with `ratePlanId` — plus an optional top-level `verify`. Items are
    grouped by Booking.com property and each property gets ONE price write and ONE rooms-to-
    sell/restrictions write, the same Booking.com requests `PUT /v1/channels/booking/availability` sends
    for the same updates. Every item is checked and resolved before anything is sent; one bad item
    refuses the batch, named as `items[i]…`. The answer lists each item (`hotelId`, `roomId`, `applied`,
    and its positions in that property's `rates` / `availability` reports) and each property's reports
    under `hotels`.

    Returns `403 listing_inactive` naming every inactive listing when any listing in the request is
    inactive; nothing is written.

    **Nights a reservation holds are not opened.** `available: true` (or `availableUnits` above 0) on a
    night a reservation holds leaves that night unchanged, because a second guest could book it. Each
    such night is listed in `keptClosed` with the reservation, and `warning` is set; every other night
    is applied as asked. **Room types with several rooms are counted, not closed:** on a Booking.com
    room type that sells more than one room, `availableUnits` is the rooms to sell that night, and
    Repull sends at most the rooms left (the room count minus the bookings Repull holds for that night).
    A night with a booking therefore still takes a lower or equal count and is not listed in
    `keptClosed`; a higher count is sent as the rooms left. Channels without a room count for the
    listing (Vrbo, Airbnb without multi-unit) get the night open while at least one room is left. To
    release a booked night, cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope:
    \"repull\"` for a channel booking).

    Args:
        body (AvailabilityBatchWriteRequest | RatePlanAvailabilityBatchWriteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AvailabilityWriteResult | RatePlanAvailabilityBatchWriteResult | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
