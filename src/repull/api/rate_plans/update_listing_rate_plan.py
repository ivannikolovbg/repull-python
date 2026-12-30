from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.rate_plan_response import RatePlanResponse
from ...models.rate_plan_update_request import RatePlanUpdateRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    rate_plan_id: str,
    *,
    body: RatePlanUpdateRequest,
    property_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["propertyId"] = property_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/listings/{id}/rate-plans/{rate_plan_id}".format(id=quote(str(id), safe=""),rate_plan_id=quote(str(rate_plan_id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | RatePlanResponse | None:
    if response.status_code == 200:
        response_200 = RatePlanResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error | RatePlanResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RatePlanUpdateRequest,
    property_id: str | Unset = UNSET,

) -> Response[Any | Error | RatePlanResponse]:
    r""" Update a rate plan

     Changes what you send. **Booking.com:** `name`; `derived` (merged into the current settings; a
    standalone plan other than the calendar plan becomes derived with `parentRatePlanId` and
    `adjustPercent`); `mealPlan` and `cancellationPolicy` (applied on every room the plan is sold on);
    `listingIds` (the full set of linked listings: new ones are linked, missing ones unlinked); `active`
    (`false` deactivates like DELETE, `true` reactivates and links the plan to its rooms again);
    `pricingType` (`standard`, `rlo`, `obp`, `los`, with `maxOccupancy` for `rlo`) on every room the
    plan is sold on.

    **Changing the pricing type removes the plan's prices on Booking.com.** Booking.com deletes the
    existing prices of each room-rate whose pricing type changes. Send `\"confirm\": true` to go ahead;
    without it the request is refused with `422 confirmation_required` and nothing is sent. The answer's
    `pricingTypeChange` says which rooms changed and `pricesRemoved`; send the prices again afterwards
    (`PUT /v1/availability/{propertyId}`). `rlo` is one price with occupancy offsets (Booking.com sets
    it with the room-rate's max occupancy — the room's max adults unless you send `maxOccupancy`); `obp`
    and `los` work only where Booking.com has enabled them for the property (otherwise `422
    booking_rejected` with Booking.com's reason). Sending the type a room already has changes nothing.

    The calendar plan can't be made derived, unlinked from its room or deactivated: `409
    calendar_plan_protected`.

    **Occupancy rules (Booking.com):** `occupancyRules: { leadingOccupancy, occupancies: [{ persons,
    additional | percentage, round? }] }`, sent on its own, sets the prices for fewer guests (derived
    pricing) — the write `PUT /v1/channels/booking/availability` with `type: \"derived-pricing\"` makes.
    The list replaces the rate plan's rules; `leadingOccupancy` must be the rate plan's `maxPersons`.
    The answer has `applied` (`verified` when read back) and the rules Booking.com holds.

    **Expedia:** the fields of `PUT /v1/channels/expedia/listings/{id}/rates/{ratePlanId}`, and
    `active`. On a derived plan, `derived: { adjustPercent }` sent on its own (with `confirm` at most)
    changes its discount; Partner Central keeps one discount per kind and room type, so while other
    plans of that kind use the old one it needs `confirm: true` (they move too and are listed in
    `alsoChanged`). A derived plan can't change parent or kind, and a standalone plan can't become
    derived (`422`): create a new derived plan instead.

    Args:
        id (int):
        rate_plan_id (str):
        property_id (str | Unset):
        body (RatePlanUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | RatePlanResponse]
     """


    kwargs = _get_kwargs(
        id=id,
rate_plan_id=rate_plan_id,
body=body,
property_id=property_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RatePlanUpdateRequest,
    property_id: str | Unset = UNSET,

) -> Any | Error | RatePlanResponse | None:
    r""" Update a rate plan

     Changes what you send. **Booking.com:** `name`; `derived` (merged into the current settings; a
    standalone plan other than the calendar plan becomes derived with `parentRatePlanId` and
    `adjustPercent`); `mealPlan` and `cancellationPolicy` (applied on every room the plan is sold on);
    `listingIds` (the full set of linked listings: new ones are linked, missing ones unlinked); `active`
    (`false` deactivates like DELETE, `true` reactivates and links the plan to its rooms again);
    `pricingType` (`standard`, `rlo`, `obp`, `los`, with `maxOccupancy` for `rlo`) on every room the
    plan is sold on.

    **Changing the pricing type removes the plan's prices on Booking.com.** Booking.com deletes the
    existing prices of each room-rate whose pricing type changes. Send `\"confirm\": true` to go ahead;
    without it the request is refused with `422 confirmation_required` and nothing is sent. The answer's
    `pricingTypeChange` says which rooms changed and `pricesRemoved`; send the prices again afterwards
    (`PUT /v1/availability/{propertyId}`). `rlo` is one price with occupancy offsets (Booking.com sets
    it with the room-rate's max occupancy — the room's max adults unless you send `maxOccupancy`); `obp`
    and `los` work only where Booking.com has enabled them for the property (otherwise `422
    booking_rejected` with Booking.com's reason). Sending the type a room already has changes nothing.

    The calendar plan can't be made derived, unlinked from its room or deactivated: `409
    calendar_plan_protected`.

    **Occupancy rules (Booking.com):** `occupancyRules: { leadingOccupancy, occupancies: [{ persons,
    additional | percentage, round? }] }`, sent on its own, sets the prices for fewer guests (derived
    pricing) — the write `PUT /v1/channels/booking/availability` with `type: \"derived-pricing\"` makes.
    The list replaces the rate plan's rules; `leadingOccupancy` must be the rate plan's `maxPersons`.
    The answer has `applied` (`verified` when read back) and the rules Booking.com holds.

    **Expedia:** the fields of `PUT /v1/channels/expedia/listings/{id}/rates/{ratePlanId}`, and
    `active`. On a derived plan, `derived: { adjustPercent }` sent on its own (with `confirm` at most)
    changes its discount; Partner Central keeps one discount per kind and room type, so while other
    plans of that kind use the old one it needs `confirm: true` (they move too and are listed in
    `alsoChanged`). A derived plan can't change parent or kind, and a standalone plan can't become
    derived (`422`): create a new derived plan instead.

    Args:
        id (int):
        rate_plan_id (str):
        property_id (str | Unset):
        body (RatePlanUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | RatePlanResponse
     """


    return sync_detailed(
        id=id,
rate_plan_id=rate_plan_id,
client=client,
body=body,
property_id=property_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RatePlanUpdateRequest,
    property_id: str | Unset = UNSET,

) -> Response[Any | Error | RatePlanResponse]:
    r""" Update a rate plan

     Changes what you send. **Booking.com:** `name`; `derived` (merged into the current settings; a
    standalone plan other than the calendar plan becomes derived with `parentRatePlanId` and
    `adjustPercent`); `mealPlan` and `cancellationPolicy` (applied on every room the plan is sold on);
    `listingIds` (the full set of linked listings: new ones are linked, missing ones unlinked); `active`
    (`false` deactivates like DELETE, `true` reactivates and links the plan to its rooms again);
    `pricingType` (`standard`, `rlo`, `obp`, `los`, with `maxOccupancy` for `rlo`) on every room the
    plan is sold on.

    **Changing the pricing type removes the plan's prices on Booking.com.** Booking.com deletes the
    existing prices of each room-rate whose pricing type changes. Send `\"confirm\": true` to go ahead;
    without it the request is refused with `422 confirmation_required` and nothing is sent. The answer's
    `pricingTypeChange` says which rooms changed and `pricesRemoved`; send the prices again afterwards
    (`PUT /v1/availability/{propertyId}`). `rlo` is one price with occupancy offsets (Booking.com sets
    it with the room-rate's max occupancy — the room's max adults unless you send `maxOccupancy`); `obp`
    and `los` work only where Booking.com has enabled them for the property (otherwise `422
    booking_rejected` with Booking.com's reason). Sending the type a room already has changes nothing.

    The calendar plan can't be made derived, unlinked from its room or deactivated: `409
    calendar_plan_protected`.

    **Occupancy rules (Booking.com):** `occupancyRules: { leadingOccupancy, occupancies: [{ persons,
    additional | percentage, round? }] }`, sent on its own, sets the prices for fewer guests (derived
    pricing) — the write `PUT /v1/channels/booking/availability` with `type: \"derived-pricing\"` makes.
    The list replaces the rate plan's rules; `leadingOccupancy` must be the rate plan's `maxPersons`.
    The answer has `applied` (`verified` when read back) and the rules Booking.com holds.

    **Expedia:** the fields of `PUT /v1/channels/expedia/listings/{id}/rates/{ratePlanId}`, and
    `active`. On a derived plan, `derived: { adjustPercent }` sent on its own (with `confirm` at most)
    changes its discount; Partner Central keeps one discount per kind and room type, so while other
    plans of that kind use the old one it needs `confirm: true` (they move too and are listed in
    `alsoChanged`). A derived plan can't change parent or kind, and a standalone plan can't become
    derived (`422`): create a new derived plan instead.

    Args:
        id (int):
        rate_plan_id (str):
        property_id (str | Unset):
        body (RatePlanUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | RatePlanResponse]
     """


    kwargs = _get_kwargs(
        id=id,
rate_plan_id=rate_plan_id,
body=body,
property_id=property_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    rate_plan_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RatePlanUpdateRequest,
    property_id: str | Unset = UNSET,

) -> Any | Error | RatePlanResponse | None:
    r""" Update a rate plan

     Changes what you send. **Booking.com:** `name`; `derived` (merged into the current settings; a
    standalone plan other than the calendar plan becomes derived with `parentRatePlanId` and
    `adjustPercent`); `mealPlan` and `cancellationPolicy` (applied on every room the plan is sold on);
    `listingIds` (the full set of linked listings: new ones are linked, missing ones unlinked); `active`
    (`false` deactivates like DELETE, `true` reactivates and links the plan to its rooms again);
    `pricingType` (`standard`, `rlo`, `obp`, `los`, with `maxOccupancy` for `rlo`) on every room the
    plan is sold on.

    **Changing the pricing type removes the plan's prices on Booking.com.** Booking.com deletes the
    existing prices of each room-rate whose pricing type changes. Send `\"confirm\": true` to go ahead;
    without it the request is refused with `422 confirmation_required` and nothing is sent. The answer's
    `pricingTypeChange` says which rooms changed and `pricesRemoved`; send the prices again afterwards
    (`PUT /v1/availability/{propertyId}`). `rlo` is one price with occupancy offsets (Booking.com sets
    it with the room-rate's max occupancy — the room's max adults unless you send `maxOccupancy`); `obp`
    and `los` work only where Booking.com has enabled them for the property (otherwise `422
    booking_rejected` with Booking.com's reason). Sending the type a room already has changes nothing.

    The calendar plan can't be made derived, unlinked from its room or deactivated: `409
    calendar_plan_protected`.

    **Occupancy rules (Booking.com):** `occupancyRules: { leadingOccupancy, occupancies: [{ persons,
    additional | percentage, round? }] }`, sent on its own, sets the prices for fewer guests (derived
    pricing) — the write `PUT /v1/channels/booking/availability` with `type: \"derived-pricing\"` makes.
    The list replaces the rate plan's rules; `leadingOccupancy` must be the rate plan's `maxPersons`.
    The answer has `applied` (`verified` when read back) and the rules Booking.com holds.

    **Expedia:** the fields of `PUT /v1/channels/expedia/listings/{id}/rates/{ratePlanId}`, and
    `active`. On a derived plan, `derived: { adjustPercent }` sent on its own (with `confirm` at most)
    changes its discount; Partner Central keeps one discount per kind and room type, so while other
    plans of that kind use the old one it needs `confirm: true` (they move too and are listed in
    `alsoChanged`). A derived plan can't change parent or kind, and a standalone plan can't become
    derived (`422`): create a new derived plan instead.

    Args:
        id (int):
        rate_plan_id (str):
        property_id (str | Unset):
        body (RatePlanUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | RatePlanResponse
     """


    return (await asyncio_detailed(
        id=id,
rate_plan_id=rate_plan_id,
client=client,
body=body,
property_id=property_id,

    )).parsed
