from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.refresh_transactions_body import RefreshTransactionsBody
from ...models.refresh_transactions_response_200 import RefreshTransactionsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: RefreshTransactionsBody | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/transactions/refresh",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RefreshTransactionsResponse200 | None:
    if response.status_code == 200:
        response_200 = RefreshTransactionsResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RefreshTransactionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RefreshTransactionsBody | Unset = UNSET,

) -> Response[Error | RefreshTransactionsResponse200]:
    """ Refresh the transactions ledger from the channels

     Read every connected account's transactions again from its channel — or one channel (`platform`) or
    one account (`account` / `account_id`) — and say per account what happened. The ledger `GET
    /v1/transactions` serves is kept up to date automatically (Airbnb hourly, Vrbo daily, Booking.com as
    payouts arrive); call this after a payout you expect has not shown up yet.

    Each account reports one `status`:

    - `refreshed` — read now, the ledger is current (Airbnb: its transactions API, inside this request).
    - `queued` — a browser read of the channel's payout pages was started and takes minutes (Vrbo,
    Booking.com Extranet, Expedia; Expedia returns its `jobId`). Read `GET /v1/transactions` again
    later; `dataFreshness` moves when it lands.
    - `skipped` — nothing to do, with the `reason`: `updated_by_booking` (Booking.com connectivity-API
    hotels: Booking.com sends payout changes as they happen), `reconnect_required` (the account's
    connection needs to be renewed), `listing_inactive` (an Expedia property that sells a listing
    inactive in Repull — its statements cannot be redacted), `no_mapped_hotels`, or `time_budget` (this
    request ran out of time before reaching the account — refresh it alone).
    - `failed` — the channel refused, with its `error` (`connection_reauth_required`,
    `airbnb_rate_limited`, …). One account failing never stops the others.

    Body and query take the same fields; all are optional. `start_date` / `end_date` bound what is read
    (default: the last 12 months, and every unpaid line).

    Args:
        body (RefreshTransactionsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RefreshTransactionsResponse200]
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
    body: RefreshTransactionsBody | Unset = UNSET,

) -> Error | RefreshTransactionsResponse200 | None:
    """ Refresh the transactions ledger from the channels

     Read every connected account's transactions again from its channel — or one channel (`platform`) or
    one account (`account` / `account_id`) — and say per account what happened. The ledger `GET
    /v1/transactions` serves is kept up to date automatically (Airbnb hourly, Vrbo daily, Booking.com as
    payouts arrive); call this after a payout you expect has not shown up yet.

    Each account reports one `status`:

    - `refreshed` — read now, the ledger is current (Airbnb: its transactions API, inside this request).
    - `queued` — a browser read of the channel's payout pages was started and takes minutes (Vrbo,
    Booking.com Extranet, Expedia; Expedia returns its `jobId`). Read `GET /v1/transactions` again
    later; `dataFreshness` moves when it lands.
    - `skipped` — nothing to do, with the `reason`: `updated_by_booking` (Booking.com connectivity-API
    hotels: Booking.com sends payout changes as they happen), `reconnect_required` (the account's
    connection needs to be renewed), `listing_inactive` (an Expedia property that sells a listing
    inactive in Repull — its statements cannot be redacted), `no_mapped_hotels`, or `time_budget` (this
    request ran out of time before reaching the account — refresh it alone).
    - `failed` — the channel refused, with its `error` (`connection_reauth_required`,
    `airbnb_rate_limited`, …). One account failing never stops the others.

    Body and query take the same fields; all are optional. `start_date` / `end_date` bound what is read
    (default: the last 12 months, and every unpaid line).

    Args:
        body (RefreshTransactionsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RefreshTransactionsResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RefreshTransactionsBody | Unset = UNSET,

) -> Response[Error | RefreshTransactionsResponse200]:
    """ Refresh the transactions ledger from the channels

     Read every connected account's transactions again from its channel — or one channel (`platform`) or
    one account (`account` / `account_id`) — and say per account what happened. The ledger `GET
    /v1/transactions` serves is kept up to date automatically (Airbnb hourly, Vrbo daily, Booking.com as
    payouts arrive); call this after a payout you expect has not shown up yet.

    Each account reports one `status`:

    - `refreshed` — read now, the ledger is current (Airbnb: its transactions API, inside this request).
    - `queued` — a browser read of the channel's payout pages was started and takes minutes (Vrbo,
    Booking.com Extranet, Expedia; Expedia returns its `jobId`). Read `GET /v1/transactions` again
    later; `dataFreshness` moves when it lands.
    - `skipped` — nothing to do, with the `reason`: `updated_by_booking` (Booking.com connectivity-API
    hotels: Booking.com sends payout changes as they happen), `reconnect_required` (the account's
    connection needs to be renewed), `listing_inactive` (an Expedia property that sells a listing
    inactive in Repull — its statements cannot be redacted), `no_mapped_hotels`, or `time_budget` (this
    request ran out of time before reaching the account — refresh it alone).
    - `failed` — the channel refused, with its `error` (`connection_reauth_required`,
    `airbnb_rate_limited`, …). One account failing never stops the others.

    Body and query take the same fields; all are optional. `start_date` / `end_date` bound what is read
    (default: the last 12 months, and every unpaid line).

    Args:
        body (RefreshTransactionsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RefreshTransactionsResponse200]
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
    body: RefreshTransactionsBody | Unset = UNSET,

) -> Error | RefreshTransactionsResponse200 | None:
    """ Refresh the transactions ledger from the channels

     Read every connected account's transactions again from its channel — or one channel (`platform`) or
    one account (`account` / `account_id`) — and say per account what happened. The ledger `GET
    /v1/transactions` serves is kept up to date automatically (Airbnb hourly, Vrbo daily, Booking.com as
    payouts arrive); call this after a payout you expect has not shown up yet.

    Each account reports one `status`:

    - `refreshed` — read now, the ledger is current (Airbnb: its transactions API, inside this request).
    - `queued` — a browser read of the channel's payout pages was started and takes minutes (Vrbo,
    Booking.com Extranet, Expedia; Expedia returns its `jobId`). Read `GET /v1/transactions` again
    later; `dataFreshness` moves when it lands.
    - `skipped` — nothing to do, with the `reason`: `updated_by_booking` (Booking.com connectivity-API
    hotels: Booking.com sends payout changes as they happen), `reconnect_required` (the account's
    connection needs to be renewed), `listing_inactive` (an Expedia property that sells a listing
    inactive in Repull — its statements cannot be redacted), `no_mapped_hotels`, or `time_budget` (this
    request ran out of time before reaching the account — refresh it alone).
    - `failed` — the channel refused, with its `error` (`connection_reauth_required`,
    `airbnb_rate_limited`, …). One account failing never stops the others.

    Body and query take the same fields; all are optional. `start_date` / `end_date` bound what is read
    (default: the last 12 months, and every unpaid line).

    Args:
        body (RefreshTransactionsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RefreshTransactionsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
