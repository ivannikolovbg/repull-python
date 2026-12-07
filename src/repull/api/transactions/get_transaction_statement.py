from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_transaction_statement_format import GetTransactionStatementFormat
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    format_: GetTransactionStatementFormat | Unset = GetTransactionStatementFormat.PDF,
    x_schema: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_schema, Unset):
        headers["X-Schema"] = x_schema



    

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/transactions/{id}/statement".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | str | None:
    if response.status_code == 200:
        response_200 = response.text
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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetTransactionStatementFormat | Unset = GetTransactionStatementFormat.PDF,
    x_schema: str | Unset = UNSET,

) -> Response[Error | str]:
    r""" Download the original payout statement

     Downloads the channel's ORIGINAL payout statement — the authoritative settlement record a host
    reconciles against — for a payout transaction. `{id}` is the payout `transactionId` (e.g.
    `booking_payout_5463377687_bank_transfer`). Repull serves the stored bytes itself (no channel
    session), so unlike the channel's own link it never expires or leaks a session. PDF by default; pass
    `?format=csv` for the CSV remittance. Returns `404` when no statement was captured for the payout
    (e.g. an upcoming payout, or a channel that has none). A statement is the channel's original
    document and cannot be redacted, so it is served only when every booking it lists is on an active
    listing: `404 not_found` when the payout paid only bookings on listings inactive in Repull (the
    ledger does not serve that payout either), and `403 listing_inactive` (with `reason:
    \"statement_covers_inactive_listings\"`) when it also paid some on active listings (the ledger shows
    those only).

    Args:
        id (str):
        format_ (GetTransactionStatementFormat | Unset):  Default:
            GetTransactionStatementFormat.PDF.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """


    kwargs = _get_kwargs(
        id=id,
format_=format_,
x_schema=x_schema,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetTransactionStatementFormat | Unset = GetTransactionStatementFormat.PDF,
    x_schema: str | Unset = UNSET,

) -> Error | str | None:
    r""" Download the original payout statement

     Downloads the channel's ORIGINAL payout statement — the authoritative settlement record a host
    reconciles against — for a payout transaction. `{id}` is the payout `transactionId` (e.g.
    `booking_payout_5463377687_bank_transfer`). Repull serves the stored bytes itself (no channel
    session), so unlike the channel's own link it never expires or leaks a session. PDF by default; pass
    `?format=csv` for the CSV remittance. Returns `404` when no statement was captured for the payout
    (e.g. an upcoming payout, or a channel that has none). A statement is the channel's original
    document and cannot be redacted, so it is served only when every booking it lists is on an active
    listing: `404 not_found` when the payout paid only bookings on listings inactive in Repull (the
    ledger does not serve that payout either), and `403 listing_inactive` (with `reason:
    \"statement_covers_inactive_listings\"`) when it also paid some on active listings (the ledger shows
    those only).

    Args:
        id (str):
        format_ (GetTransactionStatementFormat | Unset):  Default:
            GetTransactionStatementFormat.PDF.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """


    return sync_detailed(
        id=id,
client=client,
format_=format_,
x_schema=x_schema,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetTransactionStatementFormat | Unset = GetTransactionStatementFormat.PDF,
    x_schema: str | Unset = UNSET,

) -> Response[Error | str]:
    r""" Download the original payout statement

     Downloads the channel's ORIGINAL payout statement — the authoritative settlement record a host
    reconciles against — for a payout transaction. `{id}` is the payout `transactionId` (e.g.
    `booking_payout_5463377687_bank_transfer`). Repull serves the stored bytes itself (no channel
    session), so unlike the channel's own link it never expires or leaks a session. PDF by default; pass
    `?format=csv` for the CSV remittance. Returns `404` when no statement was captured for the payout
    (e.g. an upcoming payout, or a channel that has none). A statement is the channel's original
    document and cannot be redacted, so it is served only when every booking it lists is on an active
    listing: `404 not_found` when the payout paid only bookings on listings inactive in Repull (the
    ledger does not serve that payout either), and `403 listing_inactive` (with `reason:
    \"statement_covers_inactive_listings\"`) when it also paid some on active listings (the ledger shows
    those only).

    Args:
        id (str):
        format_ (GetTransactionStatementFormat | Unset):  Default:
            GetTransactionStatementFormat.PDF.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """


    kwargs = _get_kwargs(
        id=id,
format_=format_,
x_schema=x_schema,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetTransactionStatementFormat | Unset = GetTransactionStatementFormat.PDF,
    x_schema: str | Unset = UNSET,

) -> Error | str | None:
    r""" Download the original payout statement

     Downloads the channel's ORIGINAL payout statement — the authoritative settlement record a host
    reconciles against — for a payout transaction. `{id}` is the payout `transactionId` (e.g.
    `booking_payout_5463377687_bank_transfer`). Repull serves the stored bytes itself (no channel
    session), so unlike the channel's own link it never expires or leaks a session. PDF by default; pass
    `?format=csv` for the CSV remittance. Returns `404` when no statement was captured for the payout
    (e.g. an upcoming payout, or a channel that has none). A statement is the channel's original
    document and cannot be redacted, so it is served only when every booking it lists is on an active
    listing: `404 not_found` when the payout paid only bookings on listings inactive in Repull (the
    ledger does not serve that payout either), and `403 listing_inactive` (with `reason:
    \"statement_covers_inactive_listings\"`) when it also paid some on active listings (the ledger shows
    those only).

    Args:
        id (str):
        format_ (GetTransactionStatementFormat | Unset):  Default:
            GetTransactionStatementFormat.PDF.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """


    return (await asyncio_detailed(
        id=id,
client=client,
format_=format_,
x_schema=x_schema,

    )).parsed
