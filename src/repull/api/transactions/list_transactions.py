from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_transactions_platform import ListTransactionsPlatform
from ...models.list_transactions_response_200 import ListTransactionsResponse200
from ...types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime



def _get_kwargs(
    *,
    platform: ListTransactionsPlatform | Unset = UNSET,
    account: str | Unset = UNSET,
    account_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    is_payout: bool | Unset = UNSET,
    payout_id: str | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    include_total: bool | Unset = True,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_platform: str | Unset = UNSET
    if not isinstance(platform, Unset):
        json_platform = platform.value

    params["platform"] = json_platform

    params["account"] = account

    params["account_id"] = account_id

    json_start_date: str | Unset = UNSET
    if not isinstance(start_date, Unset):
        json_start_date = start_date.isoformat()
    params["start_date"] = json_start_date

    json_end_date: str | Unset = UNSET
    if not isinstance(end_date, Unset):
        json_end_date = end_date.isoformat()
    params["end_date"] = json_end_date

    params["status"] = status

    params["type"] = type_

    params["is_payout"] = is_payout

    params["payout_id"] = payout_id

    params["confirmation_code"] = confirmation_code

    params["limit"] = limit

    params["cursor"] = cursor

    params["include_total"] = include_total


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/transactions",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListTransactionsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListTransactionsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListTransactionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    platform: ListTransactionsPlatform | Unset = UNSET,
    account: str | Unset = UNSET,
    account_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    is_payout: bool | Unset = UNSET,
    payout_id: str | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    include_total: bool | Unset = True,

) -> Response[Error | ListTransactionsResponse200]:
    r""" List transactions & payments (unified ledger)

     Every channel's money in one ledger: payouts that reached the host, the lines each payout paid
    (reservations, adjustments, resolutions, cancellation fees), reservation charges, refunds, unpaid
    lines and Expedia invoices — across Airbnb, Booking.com, Vrbo and Expedia. This is the one
    transactions read: the per-channel `/v1/channels/{airbnb,booking,vrbo,expedia}/transactions`
    endpoints are deprecated and return the same rows in their old shapes.

    **Platform.** Each row carries a normalized `platform` — `booking` always means Booking.com however
    the account was connected (official API or extranet); there is no `booking_extranet`, and
    `?platform=booking` matches all of them. A property on the official connection only (no Extranet
    login) has one row per booking payout as Booking.com's Payments API reports it — `transactionId`
    `booking_api_<reservation number>`, `type: \"Payout\"`, `amount` the net payout, `grossAmount`,
    `fees.commission`, `fees.serviceFee` (payment charge), `payout.payoutId` the bank-transfer
    reference, status `COMPLETED` (paid) or `UPCOMING` (scheduled); cancelled bookings and bookings the
    guest pays at the property have no payout row. With the Extranet login connected, the Extranet
    payout import keeps the booking and carries the same Payments API numbers in `bookingPaymentsApi`.

    **Channel fields.** Every row carries `details` with one block per channel — `airbnb`, `booking`,
    `vrbo`, `expedia` — and only the row's own channel is set (the others are `null`): Airbnb's host
    service fee, cleaning fee, guest, nights and line position; Booking.com's commission, payments
    service fee, statement and Payments API breakdown; Vrbo's property number, guest and bank account;
    Expedia's payment method and invoice balance. `account` is the connected account the row belongs to,
    the same block as on reservations and webhooks.

    **Payouts.** A payout row's `amount` is the net the host received; the lines it paid share its
    `payout.payoutId` (group on it to reconcile a deposit). Airbnb and Vrbo lines sum to their payout
    exactly. `status`: `COMPLETED` (paid out), `RELEASED` (Airbnb released it, not paid out yet — the
    payout is held or accumulating) or `UPCOMING` (not released yet).

    **Order and paging.** Newest first by the row's filed date (its payout's date when settled), then by
    channel, each payout followed by its lines. Cursor-paginated; `pagination.total` counts every row
    the filters match (`include_total=false` to skip it). `dataFreshness` says when each connected
    account's ledger was last refreshed; refresh with `POST /v1/transactions/refresh`.

    Nothing about a listing that is inactive in Repull (not billed) is served — no rows, no counts, no
    totals: rows on inactive listings are left out; a payout whose lines are all on inactive listings is
    left out; a payout that also paid active listings shows only those lines, and its `amount` /
    `payout.paidOutAmount` are their sum, not the bank transfer. A row tied to no listing (an account-
    level adjustment) is served only when its account has an active listing. A payout statement that
    lists a booking not served is not linked (`payout.statementUnavailableReason:
    \"covers_inactive_listings\"`), and an Expedia property that sells an inactive listing is not served
    (its statements cannot be redacted). Activate the listings to see their rows.

    Args:
        platform (ListTransactionsPlatform | Unset):
        account (str | Unset):  Example: airbnb:10000001.
        account_id (str | Unset):  Example: 10000001.
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (str | Unset):  Example: COMPLETED.
        type_ (str | Unset):
        is_payout (bool | Unset):
        payout_id (str | Unset):
        confirmation_code (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTransactionsResponse200]
     """


    kwargs = _get_kwargs(
        platform=platform,
account=account,
account_id=account_id,
start_date=start_date,
end_date=end_date,
status=status,
type_=type_,
is_payout=is_payout,
payout_id=payout_id,
confirmation_code=confirmation_code,
limit=limit,
cursor=cursor,
include_total=include_total,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    platform: ListTransactionsPlatform | Unset = UNSET,
    account: str | Unset = UNSET,
    account_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    is_payout: bool | Unset = UNSET,
    payout_id: str | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    include_total: bool | Unset = True,

) -> Error | ListTransactionsResponse200 | None:
    r""" List transactions & payments (unified ledger)

     Every channel's money in one ledger: payouts that reached the host, the lines each payout paid
    (reservations, adjustments, resolutions, cancellation fees), reservation charges, refunds, unpaid
    lines and Expedia invoices — across Airbnb, Booking.com, Vrbo and Expedia. This is the one
    transactions read: the per-channel `/v1/channels/{airbnb,booking,vrbo,expedia}/transactions`
    endpoints are deprecated and return the same rows in their old shapes.

    **Platform.** Each row carries a normalized `platform` — `booking` always means Booking.com however
    the account was connected (official API or extranet); there is no `booking_extranet`, and
    `?platform=booking` matches all of them. A property on the official connection only (no Extranet
    login) has one row per booking payout as Booking.com's Payments API reports it — `transactionId`
    `booking_api_<reservation number>`, `type: \"Payout\"`, `amount` the net payout, `grossAmount`,
    `fees.commission`, `fees.serviceFee` (payment charge), `payout.payoutId` the bank-transfer
    reference, status `COMPLETED` (paid) or `UPCOMING` (scheduled); cancelled bookings and bookings the
    guest pays at the property have no payout row. With the Extranet login connected, the Extranet
    payout import keeps the booking and carries the same Payments API numbers in `bookingPaymentsApi`.

    **Channel fields.** Every row carries `details` with one block per channel — `airbnb`, `booking`,
    `vrbo`, `expedia` — and only the row's own channel is set (the others are `null`): Airbnb's host
    service fee, cleaning fee, guest, nights and line position; Booking.com's commission, payments
    service fee, statement and Payments API breakdown; Vrbo's property number, guest and bank account;
    Expedia's payment method and invoice balance. `account` is the connected account the row belongs to,
    the same block as on reservations and webhooks.

    **Payouts.** A payout row's `amount` is the net the host received; the lines it paid share its
    `payout.payoutId` (group on it to reconcile a deposit). Airbnb and Vrbo lines sum to their payout
    exactly. `status`: `COMPLETED` (paid out), `RELEASED` (Airbnb released it, not paid out yet — the
    payout is held or accumulating) or `UPCOMING` (not released yet).

    **Order and paging.** Newest first by the row's filed date (its payout's date when settled), then by
    channel, each payout followed by its lines. Cursor-paginated; `pagination.total` counts every row
    the filters match (`include_total=false` to skip it). `dataFreshness` says when each connected
    account's ledger was last refreshed; refresh with `POST /v1/transactions/refresh`.

    Nothing about a listing that is inactive in Repull (not billed) is served — no rows, no counts, no
    totals: rows on inactive listings are left out; a payout whose lines are all on inactive listings is
    left out; a payout that also paid active listings shows only those lines, and its `amount` /
    `payout.paidOutAmount` are their sum, not the bank transfer. A row tied to no listing (an account-
    level adjustment) is served only when its account has an active listing. A payout statement that
    lists a booking not served is not linked (`payout.statementUnavailableReason:
    \"covers_inactive_listings\"`), and an Expedia property that sells an inactive listing is not served
    (its statements cannot be redacted). Activate the listings to see their rows.

    Args:
        platform (ListTransactionsPlatform | Unset):
        account (str | Unset):  Example: airbnb:10000001.
        account_id (str | Unset):  Example: 10000001.
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (str | Unset):  Example: COMPLETED.
        type_ (str | Unset):
        is_payout (bool | Unset):
        payout_id (str | Unset):
        confirmation_code (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTransactionsResponse200
     """


    return sync_detailed(
        client=client,
platform=platform,
account=account,
account_id=account_id,
start_date=start_date,
end_date=end_date,
status=status,
type_=type_,
is_payout=is_payout,
payout_id=payout_id,
confirmation_code=confirmation_code,
limit=limit,
cursor=cursor,
include_total=include_total,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    platform: ListTransactionsPlatform | Unset = UNSET,
    account: str | Unset = UNSET,
    account_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    is_payout: bool | Unset = UNSET,
    payout_id: str | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    include_total: bool | Unset = True,

) -> Response[Error | ListTransactionsResponse200]:
    r""" List transactions & payments (unified ledger)

     Every channel's money in one ledger: payouts that reached the host, the lines each payout paid
    (reservations, adjustments, resolutions, cancellation fees), reservation charges, refunds, unpaid
    lines and Expedia invoices — across Airbnb, Booking.com, Vrbo and Expedia. This is the one
    transactions read: the per-channel `/v1/channels/{airbnb,booking,vrbo,expedia}/transactions`
    endpoints are deprecated and return the same rows in their old shapes.

    **Platform.** Each row carries a normalized `platform` — `booking` always means Booking.com however
    the account was connected (official API or extranet); there is no `booking_extranet`, and
    `?platform=booking` matches all of them. A property on the official connection only (no Extranet
    login) has one row per booking payout as Booking.com's Payments API reports it — `transactionId`
    `booking_api_<reservation number>`, `type: \"Payout\"`, `amount` the net payout, `grossAmount`,
    `fees.commission`, `fees.serviceFee` (payment charge), `payout.payoutId` the bank-transfer
    reference, status `COMPLETED` (paid) or `UPCOMING` (scheduled); cancelled bookings and bookings the
    guest pays at the property have no payout row. With the Extranet login connected, the Extranet
    payout import keeps the booking and carries the same Payments API numbers in `bookingPaymentsApi`.

    **Channel fields.** Every row carries `details` with one block per channel — `airbnb`, `booking`,
    `vrbo`, `expedia` — and only the row's own channel is set (the others are `null`): Airbnb's host
    service fee, cleaning fee, guest, nights and line position; Booking.com's commission, payments
    service fee, statement and Payments API breakdown; Vrbo's property number, guest and bank account;
    Expedia's payment method and invoice balance. `account` is the connected account the row belongs to,
    the same block as on reservations and webhooks.

    **Payouts.** A payout row's `amount` is the net the host received; the lines it paid share its
    `payout.payoutId` (group on it to reconcile a deposit). Airbnb and Vrbo lines sum to their payout
    exactly. `status`: `COMPLETED` (paid out), `RELEASED` (Airbnb released it, not paid out yet — the
    payout is held or accumulating) or `UPCOMING` (not released yet).

    **Order and paging.** Newest first by the row's filed date (its payout's date when settled), then by
    channel, each payout followed by its lines. Cursor-paginated; `pagination.total` counts every row
    the filters match (`include_total=false` to skip it). `dataFreshness` says when each connected
    account's ledger was last refreshed; refresh with `POST /v1/transactions/refresh`.

    Nothing about a listing that is inactive in Repull (not billed) is served — no rows, no counts, no
    totals: rows on inactive listings are left out; a payout whose lines are all on inactive listings is
    left out; a payout that also paid active listings shows only those lines, and its `amount` /
    `payout.paidOutAmount` are their sum, not the bank transfer. A row tied to no listing (an account-
    level adjustment) is served only when its account has an active listing. A payout statement that
    lists a booking not served is not linked (`payout.statementUnavailableReason:
    \"covers_inactive_listings\"`), and an Expedia property that sells an inactive listing is not served
    (its statements cannot be redacted). Activate the listings to see their rows.

    Args:
        platform (ListTransactionsPlatform | Unset):
        account (str | Unset):  Example: airbnb:10000001.
        account_id (str | Unset):  Example: 10000001.
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (str | Unset):  Example: COMPLETED.
        type_ (str | Unset):
        is_payout (bool | Unset):
        payout_id (str | Unset):
        confirmation_code (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTransactionsResponse200]
     """


    kwargs = _get_kwargs(
        platform=platform,
account=account,
account_id=account_id,
start_date=start_date,
end_date=end_date,
status=status,
type_=type_,
is_payout=is_payout,
payout_id=payout_id,
confirmation_code=confirmation_code,
limit=limit,
cursor=cursor,
include_total=include_total,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    platform: ListTransactionsPlatform | Unset = UNSET,
    account: str | Unset = UNSET,
    account_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    is_payout: bool | Unset = UNSET,
    payout_id: str | Unset = UNSET,
    confirmation_code: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    include_total: bool | Unset = True,

) -> Error | ListTransactionsResponse200 | None:
    r""" List transactions & payments (unified ledger)

     Every channel's money in one ledger: payouts that reached the host, the lines each payout paid
    (reservations, adjustments, resolutions, cancellation fees), reservation charges, refunds, unpaid
    lines and Expedia invoices — across Airbnb, Booking.com, Vrbo and Expedia. This is the one
    transactions read: the per-channel `/v1/channels/{airbnb,booking,vrbo,expedia}/transactions`
    endpoints are deprecated and return the same rows in their old shapes.

    **Platform.** Each row carries a normalized `platform` — `booking` always means Booking.com however
    the account was connected (official API or extranet); there is no `booking_extranet`, and
    `?platform=booking` matches all of them. A property on the official connection only (no Extranet
    login) has one row per booking payout as Booking.com's Payments API reports it — `transactionId`
    `booking_api_<reservation number>`, `type: \"Payout\"`, `amount` the net payout, `grossAmount`,
    `fees.commission`, `fees.serviceFee` (payment charge), `payout.payoutId` the bank-transfer
    reference, status `COMPLETED` (paid) or `UPCOMING` (scheduled); cancelled bookings and bookings the
    guest pays at the property have no payout row. With the Extranet login connected, the Extranet
    payout import keeps the booking and carries the same Payments API numbers in `bookingPaymentsApi`.

    **Channel fields.** Every row carries `details` with one block per channel — `airbnb`, `booking`,
    `vrbo`, `expedia` — and only the row's own channel is set (the others are `null`): Airbnb's host
    service fee, cleaning fee, guest, nights and line position; Booking.com's commission, payments
    service fee, statement and Payments API breakdown; Vrbo's property number, guest and bank account;
    Expedia's payment method and invoice balance. `account` is the connected account the row belongs to,
    the same block as on reservations and webhooks.

    **Payouts.** A payout row's `amount` is the net the host received; the lines it paid share its
    `payout.payoutId` (group on it to reconcile a deposit). Airbnb and Vrbo lines sum to their payout
    exactly. `status`: `COMPLETED` (paid out), `RELEASED` (Airbnb released it, not paid out yet — the
    payout is held or accumulating) or `UPCOMING` (not released yet).

    **Order and paging.** Newest first by the row's filed date (its payout's date when settled), then by
    channel, each payout followed by its lines. Cursor-paginated; `pagination.total` counts every row
    the filters match (`include_total=false` to skip it). `dataFreshness` says when each connected
    account's ledger was last refreshed; refresh with `POST /v1/transactions/refresh`.

    Nothing about a listing that is inactive in Repull (not billed) is served — no rows, no counts, no
    totals: rows on inactive listings are left out; a payout whose lines are all on inactive listings is
    left out; a payout that also paid active listings shows only those lines, and its `amount` /
    `payout.paidOutAmount` are their sum, not the bank transfer. A row tied to no listing (an account-
    level adjustment) is served only when its account has an active listing. A payout statement that
    lists a booking not served is not linked (`payout.statementUnavailableReason:
    \"covers_inactive_listings\"`), and an Expedia property that sells an inactive listing is not served
    (its statements cannot be redacted). Activate the listings to see their rows.

    Args:
        platform (ListTransactionsPlatform | Unset):
        account (str | Unset):  Example: airbnb:10000001.
        account_id (str | Unset):  Example: 10000001.
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (str | Unset):  Example: COMPLETED.
        type_ (str | Unset):
        is_payout (bool | Unset):
        payout_id (str | Unset):
        confirmation_code (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTransactionsResponse200
     """


    return (await asyncio_detailed(
        client=client,
platform=platform,
account=account,
account_id=account_id,
start_date=start_date,
end_date=end_date,
status=status,
type_=type_,
is_payout=is_payout,
payout_id=payout_id,
confirmation_code=confirmation_code,
limit=limit,
cursor=cursor,
include_total=include_total,

    )).parsed
