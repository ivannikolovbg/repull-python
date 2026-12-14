from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.listing_active_request import ListingActiveRequest
from ...models.listing_active_response import ListingActiveResponse
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ListingActiveRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/listings/{id}".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | ListingActiveResponse | None:
    if response.status_code == 200:
        response_200 = ListingActiveResponse.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())



        return response_402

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error | ListingActiveResponse]:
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
    body: ListingActiveRequest,

) -> Response[Any | Error | ListingActiveResponse]:
    r""" Deactivate or reactivate a listing, or set its units (Airbnb multi-unit)

     Toggle a listing's active state. Send `{ \"active\": false }` to **deactivate** (exclude the listing
    from Repull) or `{ \"active\": true }` to **reactivate** it.

    \"Deactivate\" keeps the listing row — it is NOT a hard delete, and it NEVER touches the upstream
    channel (Airbnb / Hospitable / Booking.com). Repull only mutates its own copy of the inventory.
    Activating opens the listing's Booking.com property if Booking.com still has it in a build stage and
    its check passes; `bookingProperties` in the response says what happened. Deactivating is the self-
    serve way to get back under the plan-listings cap without paying.

    Reactivation respects the plan-listings cap: if activating this listing would push you over the cap
    for your tier, the call returns `402 listings_limit_exceeded` and the listing stays inactive.
    Deactivate another listing or upgrade first.

    Idempotent: setting a listing to the state it's already in returns 200.

    To change many listings at once, all or nothing, use `POST /v1/listings/status`.

    **Airbnb multi-unit (`unitCount`).** Send `{ \"unitCount\": N }` (2 or more) to make an Airbnb
    listing sell N identical units, in step with every other channel. The listing must be linked to
    Airbnb through a Full access connection and must not be an Airbnb `house`. Repull sets the total on
    Airbnb, tags the listing with the Repull hotel id, and in the same step pushes the recount of the
    whole calendar window to every channel in one batch, so nights holding reservations never reopen.
    From then on every booking, change or cancellation sends the units left to Airbnb
    (`available_count`) and Booking.com; channels without unit counts (Vrbo) stay open while at least 1
    unit is left. Airbnb's and Booking.com's own counts never turn this on.
    `capabilities.inventory.unitsToSell` on `GET /v1/listings/{id}` reports the result. Refusals change
    nothing: `422 airbnb_rejected` (Airbnb `house`, or Airbnb refused the total), `409 managed_by_pms`,
    `403 listing_not_api_connected` (Read only or Messaging & reviews connection), `409 invalid_state`
    (units from another source), `403 forbidden` (not open to the workspace yet).

    Args:
        id (int):
        body (ListingActiveRequest): Send `active`, `unitCount`, or both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ListingActiveResponse]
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
    body: ListingActiveRequest,

) -> Any | Error | ListingActiveResponse | None:
    r""" Deactivate or reactivate a listing, or set its units (Airbnb multi-unit)

     Toggle a listing's active state. Send `{ \"active\": false }` to **deactivate** (exclude the listing
    from Repull) or `{ \"active\": true }` to **reactivate** it.

    \"Deactivate\" keeps the listing row — it is NOT a hard delete, and it NEVER touches the upstream
    channel (Airbnb / Hospitable / Booking.com). Repull only mutates its own copy of the inventory.
    Activating opens the listing's Booking.com property if Booking.com still has it in a build stage and
    its check passes; `bookingProperties` in the response says what happened. Deactivating is the self-
    serve way to get back under the plan-listings cap without paying.

    Reactivation respects the plan-listings cap: if activating this listing would push you over the cap
    for your tier, the call returns `402 listings_limit_exceeded` and the listing stays inactive.
    Deactivate another listing or upgrade first.

    Idempotent: setting a listing to the state it's already in returns 200.

    To change many listings at once, all or nothing, use `POST /v1/listings/status`.

    **Airbnb multi-unit (`unitCount`).** Send `{ \"unitCount\": N }` (2 or more) to make an Airbnb
    listing sell N identical units, in step with every other channel. The listing must be linked to
    Airbnb through a Full access connection and must not be an Airbnb `house`. Repull sets the total on
    Airbnb, tags the listing with the Repull hotel id, and in the same step pushes the recount of the
    whole calendar window to every channel in one batch, so nights holding reservations never reopen.
    From then on every booking, change or cancellation sends the units left to Airbnb
    (`available_count`) and Booking.com; channels without unit counts (Vrbo) stay open while at least 1
    unit is left. Airbnb's and Booking.com's own counts never turn this on.
    `capabilities.inventory.unitsToSell` on `GET /v1/listings/{id}` reports the result. Refusals change
    nothing: `422 airbnb_rejected` (Airbnb `house`, or Airbnb refused the total), `409 managed_by_pms`,
    `403 listing_not_api_connected` (Read only or Messaging & reviews connection), `409 invalid_state`
    (units from another source), `403 forbidden` (not open to the workspace yet).

    Args:
        id (int):
        body (ListingActiveRequest): Send `active`, `unitCount`, or both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ListingActiveResponse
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
    body: ListingActiveRequest,

) -> Response[Any | Error | ListingActiveResponse]:
    r""" Deactivate or reactivate a listing, or set its units (Airbnb multi-unit)

     Toggle a listing's active state. Send `{ \"active\": false }` to **deactivate** (exclude the listing
    from Repull) or `{ \"active\": true }` to **reactivate** it.

    \"Deactivate\" keeps the listing row — it is NOT a hard delete, and it NEVER touches the upstream
    channel (Airbnb / Hospitable / Booking.com). Repull only mutates its own copy of the inventory.
    Activating opens the listing's Booking.com property if Booking.com still has it in a build stage and
    its check passes; `bookingProperties` in the response says what happened. Deactivating is the self-
    serve way to get back under the plan-listings cap without paying.

    Reactivation respects the plan-listings cap: if activating this listing would push you over the cap
    for your tier, the call returns `402 listings_limit_exceeded` and the listing stays inactive.
    Deactivate another listing or upgrade first.

    Idempotent: setting a listing to the state it's already in returns 200.

    To change many listings at once, all or nothing, use `POST /v1/listings/status`.

    **Airbnb multi-unit (`unitCount`).** Send `{ \"unitCount\": N }` (2 or more) to make an Airbnb
    listing sell N identical units, in step with every other channel. The listing must be linked to
    Airbnb through a Full access connection and must not be an Airbnb `house`. Repull sets the total on
    Airbnb, tags the listing with the Repull hotel id, and in the same step pushes the recount of the
    whole calendar window to every channel in one batch, so nights holding reservations never reopen.
    From then on every booking, change or cancellation sends the units left to Airbnb
    (`available_count`) and Booking.com; channels without unit counts (Vrbo) stay open while at least 1
    unit is left. Airbnb's and Booking.com's own counts never turn this on.
    `capabilities.inventory.unitsToSell` on `GET /v1/listings/{id}` reports the result. Refusals change
    nothing: `422 airbnb_rejected` (Airbnb `house`, or Airbnb refused the total), `409 managed_by_pms`,
    `403 listing_not_api_connected` (Read only or Messaging & reviews connection), `409 invalid_state`
    (units from another source), `403 forbidden` (not open to the workspace yet).

    Args:
        id (int):
        body (ListingActiveRequest): Send `active`, `unitCount`, or both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ListingActiveResponse]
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
    body: ListingActiveRequest,

) -> Any | Error | ListingActiveResponse | None:
    r""" Deactivate or reactivate a listing, or set its units (Airbnb multi-unit)

     Toggle a listing's active state. Send `{ \"active\": false }` to **deactivate** (exclude the listing
    from Repull) or `{ \"active\": true }` to **reactivate** it.

    \"Deactivate\" keeps the listing row — it is NOT a hard delete, and it NEVER touches the upstream
    channel (Airbnb / Hospitable / Booking.com). Repull only mutates its own copy of the inventory.
    Activating opens the listing's Booking.com property if Booking.com still has it in a build stage and
    its check passes; `bookingProperties` in the response says what happened. Deactivating is the self-
    serve way to get back under the plan-listings cap without paying.

    Reactivation respects the plan-listings cap: if activating this listing would push you over the cap
    for your tier, the call returns `402 listings_limit_exceeded` and the listing stays inactive.
    Deactivate another listing or upgrade first.

    Idempotent: setting a listing to the state it's already in returns 200.

    To change many listings at once, all or nothing, use `POST /v1/listings/status`.

    **Airbnb multi-unit (`unitCount`).** Send `{ \"unitCount\": N }` (2 or more) to make an Airbnb
    listing sell N identical units, in step with every other channel. The listing must be linked to
    Airbnb through a Full access connection and must not be an Airbnb `house`. Repull sets the total on
    Airbnb, tags the listing with the Repull hotel id, and in the same step pushes the recount of the
    whole calendar window to every channel in one batch, so nights holding reservations never reopen.
    From then on every booking, change or cancellation sends the units left to Airbnb
    (`available_count`) and Booking.com; channels without unit counts (Vrbo) stay open while at least 1
    unit is left. Airbnb's and Booking.com's own counts never turn this on.
    `capabilities.inventory.unitsToSell` on `GET /v1/listings/{id}` reports the result. Refusals change
    nothing: `422 airbnb_rejected` (Airbnb `house`, or Airbnb refused the total), `409 managed_by_pms`,
    `403 listing_not_api_connected` (Read only or Messaging & reviews connection), `409 invalid_state`
    (units from another source), `403 forbidden` (not open to the workspace yet).

    Args:
        id (int):
        body (ListingActiveRequest): Send `active`, `unitCount`, or both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ListingActiveResponse
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
