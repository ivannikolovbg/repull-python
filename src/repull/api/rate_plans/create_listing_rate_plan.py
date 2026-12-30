from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.rate_plan_create_request import RatePlanCreateRequest
from ...models.rate_plan_response import RatePlanResponse
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: RatePlanCreateRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/listings/{id}/rate-plans".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | RatePlanResponse | None:
    if response.status_code == 200:
        response_200 = RatePlanResponse.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = RatePlanResponse.from_dict(response.json())



        return response_201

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
    *,
    client: AuthenticatedClient | Client,
    body: RatePlanCreateRequest,

) -> Response[Any | Error | RatePlanResponse]:
    r""" Create a rate plan

     Creates a rate plan on the listing's Booking.com property or Expedia room type. Read `GET
    /v1/listings/{id}/rate-plans/catalog` first.

    **Booking.com:** `type: standalone` or `derived`. A derived plan follows its parent's price with
    `adjustPercent` (-10 = 10% cheaper) and, by default, its restrictions and closed dates; it can't
    derive from another derived plan. Set `mealPlan` and `cancellationPolicy` (a property holds at most
    7 cancellation policies). The plan is linked to the rooms of `listingIds` (default: this listing)
    and is sold there right away. The calendar keeps pricing the plan it already priced: a new plan
    never takes over the listing calendar.

    **Expedia:** a standalone plan takes the fields of `POST /v1/channels/expedia/listings/{id}/rates`
    (`name`, `baseRate`, …). A derived plan takes the Booking.com shape — `type: derived`, `derived: {
    parentRatePlanId, adjustPercent, kind }` — and Partner Central makes it as a linked child of the
    parent (a standalone plan of the listing's room type): `kind: non_refundable` (sold to every
    traveler, non-refundable; `cancellationPolicy: \"non_refundable\"` alone means this kind) or `kind:
    package` (sold only in Expedia packages, under the parent's policy). It is priced at a percent off
    the parent (`adjustPercent` below 0, within Partner Central's limits for the property; there is no
    fixed-amount derived plan) and always follows the parent's rate, restrictions and closed dates.
    Partner Central names it after its parent (`name` is not applied; rename it with PATCH). **One
    discount per kind and room type:** a discount different from the one the room type's other plans of
    that kind use changes them too — send `confirm: true` (they are listed in `alsoChanged`), otherwise
    `422 confirmation_required`. Anything Partner Central can't do (a price above the parent, a fixed
    amount, unlinked restrictions, another cancellation policy, meal plans, other listings) is `422
    invalid_params` naming the field; an ineligible parent is `422 parent_not_found`; a `non_refundable`
    plan on a room type with no refundable standalone plan is `422 no_refundable_parent`. Where Partner
    Central doesn't offer linked plans on the property right now (it answers with its own error), a
    derived create is `422 derived_not_available` and the catalog says `capabilities.derived: false`
    with `derived.reason`; set the plan up in Partner Central or try again later. When Partner Central
    can't say which plans are derived, `GET …/rate-plans` says so in `linkErrors` and `warnings`.

    Refusals: `409 rate_plan_name_taken`, `422 rate_plan_limit` (200 active plans), `422
    cancellation_policy_limit`, `422 parent_not_found`, `422 parent_is_derived`, `422
    listings_not_same_property`, `422 not_available_on_extranet`, `422 rate_plans_not_supported`
    (Airbnb, Vrbo). `502 rate_plan_partial`: the plan was created but a room link failed — the plan is
    in `ratePlan`.

    Args:
        id (int):
        body (RatePlanCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | RatePlanResponse]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: RatePlanCreateRequest,

) -> Any | Error | RatePlanResponse | None:
    r""" Create a rate plan

     Creates a rate plan on the listing's Booking.com property or Expedia room type. Read `GET
    /v1/listings/{id}/rate-plans/catalog` first.

    **Booking.com:** `type: standalone` or `derived`. A derived plan follows its parent's price with
    `adjustPercent` (-10 = 10% cheaper) and, by default, its restrictions and closed dates; it can't
    derive from another derived plan. Set `mealPlan` and `cancellationPolicy` (a property holds at most
    7 cancellation policies). The plan is linked to the rooms of `listingIds` (default: this listing)
    and is sold there right away. The calendar keeps pricing the plan it already priced: a new plan
    never takes over the listing calendar.

    **Expedia:** a standalone plan takes the fields of `POST /v1/channels/expedia/listings/{id}/rates`
    (`name`, `baseRate`, …). A derived plan takes the Booking.com shape — `type: derived`, `derived: {
    parentRatePlanId, adjustPercent, kind }` — and Partner Central makes it as a linked child of the
    parent (a standalone plan of the listing's room type): `kind: non_refundable` (sold to every
    traveler, non-refundable; `cancellationPolicy: \"non_refundable\"` alone means this kind) or `kind:
    package` (sold only in Expedia packages, under the parent's policy). It is priced at a percent off
    the parent (`adjustPercent` below 0, within Partner Central's limits for the property; there is no
    fixed-amount derived plan) and always follows the parent's rate, restrictions and closed dates.
    Partner Central names it after its parent (`name` is not applied; rename it with PATCH). **One
    discount per kind and room type:** a discount different from the one the room type's other plans of
    that kind use changes them too — send `confirm: true` (they are listed in `alsoChanged`), otherwise
    `422 confirmation_required`. Anything Partner Central can't do (a price above the parent, a fixed
    amount, unlinked restrictions, another cancellation policy, meal plans, other listings) is `422
    invalid_params` naming the field; an ineligible parent is `422 parent_not_found`; a `non_refundable`
    plan on a room type with no refundable standalone plan is `422 no_refundable_parent`. Where Partner
    Central doesn't offer linked plans on the property right now (it answers with its own error), a
    derived create is `422 derived_not_available` and the catalog says `capabilities.derived: false`
    with `derived.reason`; set the plan up in Partner Central or try again later. When Partner Central
    can't say which plans are derived, `GET …/rate-plans` says so in `linkErrors` and `warnings`.

    Refusals: `409 rate_plan_name_taken`, `422 rate_plan_limit` (200 active plans), `422
    cancellation_policy_limit`, `422 parent_not_found`, `422 parent_is_derived`, `422
    listings_not_same_property`, `422 not_available_on_extranet`, `422 rate_plans_not_supported`
    (Airbnb, Vrbo). `502 rate_plan_partial`: the plan was created but a room link failed — the plan is
    in `ratePlan`.

    Args:
        id (int):
        body (RatePlanCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | RatePlanResponse
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: RatePlanCreateRequest,

) -> Response[Any | Error | RatePlanResponse]:
    r""" Create a rate plan

     Creates a rate plan on the listing's Booking.com property or Expedia room type. Read `GET
    /v1/listings/{id}/rate-plans/catalog` first.

    **Booking.com:** `type: standalone` or `derived`. A derived plan follows its parent's price with
    `adjustPercent` (-10 = 10% cheaper) and, by default, its restrictions and closed dates; it can't
    derive from another derived plan. Set `mealPlan` and `cancellationPolicy` (a property holds at most
    7 cancellation policies). The plan is linked to the rooms of `listingIds` (default: this listing)
    and is sold there right away. The calendar keeps pricing the plan it already priced: a new plan
    never takes over the listing calendar.

    **Expedia:** a standalone plan takes the fields of `POST /v1/channels/expedia/listings/{id}/rates`
    (`name`, `baseRate`, …). A derived plan takes the Booking.com shape — `type: derived`, `derived: {
    parentRatePlanId, adjustPercent, kind }` — and Partner Central makes it as a linked child of the
    parent (a standalone plan of the listing's room type): `kind: non_refundable` (sold to every
    traveler, non-refundable; `cancellationPolicy: \"non_refundable\"` alone means this kind) or `kind:
    package` (sold only in Expedia packages, under the parent's policy). It is priced at a percent off
    the parent (`adjustPercent` below 0, within Partner Central's limits for the property; there is no
    fixed-amount derived plan) and always follows the parent's rate, restrictions and closed dates.
    Partner Central names it after its parent (`name` is not applied; rename it with PATCH). **One
    discount per kind and room type:** a discount different from the one the room type's other plans of
    that kind use changes them too — send `confirm: true` (they are listed in `alsoChanged`), otherwise
    `422 confirmation_required`. Anything Partner Central can't do (a price above the parent, a fixed
    amount, unlinked restrictions, another cancellation policy, meal plans, other listings) is `422
    invalid_params` naming the field; an ineligible parent is `422 parent_not_found`; a `non_refundable`
    plan on a room type with no refundable standalone plan is `422 no_refundable_parent`. Where Partner
    Central doesn't offer linked plans on the property right now (it answers with its own error), a
    derived create is `422 derived_not_available` and the catalog says `capabilities.derived: false`
    with `derived.reason`; set the plan up in Partner Central or try again later. When Partner Central
    can't say which plans are derived, `GET …/rate-plans` says so in `linkErrors` and `warnings`.

    Refusals: `409 rate_plan_name_taken`, `422 rate_plan_limit` (200 active plans), `422
    cancellation_policy_limit`, `422 parent_not_found`, `422 parent_is_derived`, `422
    listings_not_same_property`, `422 not_available_on_extranet`, `422 rate_plans_not_supported`
    (Airbnb, Vrbo). `502 rate_plan_partial`: the plan was created but a room link failed — the plan is
    in `ratePlan`.

    Args:
        id (int):
        body (RatePlanCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | RatePlanResponse]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: RatePlanCreateRequest,

) -> Any | Error | RatePlanResponse | None:
    r""" Create a rate plan

     Creates a rate plan on the listing's Booking.com property or Expedia room type. Read `GET
    /v1/listings/{id}/rate-plans/catalog` first.

    **Booking.com:** `type: standalone` or `derived`. A derived plan follows its parent's price with
    `adjustPercent` (-10 = 10% cheaper) and, by default, its restrictions and closed dates; it can't
    derive from another derived plan. Set `mealPlan` and `cancellationPolicy` (a property holds at most
    7 cancellation policies). The plan is linked to the rooms of `listingIds` (default: this listing)
    and is sold there right away. The calendar keeps pricing the plan it already priced: a new plan
    never takes over the listing calendar.

    **Expedia:** a standalone plan takes the fields of `POST /v1/channels/expedia/listings/{id}/rates`
    (`name`, `baseRate`, …). A derived plan takes the Booking.com shape — `type: derived`, `derived: {
    parentRatePlanId, adjustPercent, kind }` — and Partner Central makes it as a linked child of the
    parent (a standalone plan of the listing's room type): `kind: non_refundable` (sold to every
    traveler, non-refundable; `cancellationPolicy: \"non_refundable\"` alone means this kind) or `kind:
    package` (sold only in Expedia packages, under the parent's policy). It is priced at a percent off
    the parent (`adjustPercent` below 0, within Partner Central's limits for the property; there is no
    fixed-amount derived plan) and always follows the parent's rate, restrictions and closed dates.
    Partner Central names it after its parent (`name` is not applied; rename it with PATCH). **One
    discount per kind and room type:** a discount different from the one the room type's other plans of
    that kind use changes them too — send `confirm: true` (they are listed in `alsoChanged`), otherwise
    `422 confirmation_required`. Anything Partner Central can't do (a price above the parent, a fixed
    amount, unlinked restrictions, another cancellation policy, meal plans, other listings) is `422
    invalid_params` naming the field; an ineligible parent is `422 parent_not_found`; a `non_refundable`
    plan on a room type with no refundable standalone plan is `422 no_refundable_parent`. Where Partner
    Central doesn't offer linked plans on the property right now (it answers with its own error), a
    derived create is `422 derived_not_available` and the catalog says `capabilities.derived: false`
    with `derived.reason`; set the plan up in Partner Central or try again later. When Partner Central
    can't say which plans are derived, `GET …/rate-plans` says so in `linkErrors` and `warnings`.

    Refusals: `409 rate_plan_name_taken`, `422 rate_plan_limit` (200 active plans), `422
    cancellation_policy_limit`, `422 parent_not_found`, `422 parent_is_derived`, `422
    listings_not_same_property`, `422 not_available_on_extranet`, `422 rate_plans_not_supported`
    (Airbnb, Vrbo). `502 rate_plan_partial`: the plan was created but a room link failed — the plan is
    in `ratePlan`.

    Args:
        id (int):
        body (RatePlanCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | RatePlanResponse
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
