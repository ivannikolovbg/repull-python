from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_usage_spend_cap_body import SetUsageSpendCapBody
from ...models.spend_cap import SpendCap
from typing import cast



def _get_kwargs(
    *,
    body: SetUsageSpendCapBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/usage/spend-cap",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SpendCap | None:
    if response.status_code == 200:
        response_200 = SpendCap.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SpendCap]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetUsageSpendCapBody,

) -> Response[Error | SpendCap]:
    """ Set the monthly spend cap

     Set, change or remove (`null`) the hard monthly cap on what the account spends on requests beyond
    its plan's included quota (billed from credits at $1 per 1,000 requests). Once this month's overage
    spend reaches the cap, requests past the quota get `402 spend_cap_reached` until the cap is raised
    or removed, or the month resets (UTC). Usage, billing, Connect and webhook deliveries are never
    blocked, so this call always works, even with the cap reached. A new cap applies within a minute.
    The cap covers the account and all its sub-workspaces; the account owner is emailed at 80% and 100%
    of it. `0` allows no spend beyond the quota. Also settable in Dashboard → Billing.

    Args:
        body (SetUsageSpendCapBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SpendCap]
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
    body: SetUsageSpendCapBody,

) -> Error | SpendCap | None:
    """ Set the monthly spend cap

     Set, change or remove (`null`) the hard monthly cap on what the account spends on requests beyond
    its plan's included quota (billed from credits at $1 per 1,000 requests). Once this month's overage
    spend reaches the cap, requests past the quota get `402 spend_cap_reached` until the cap is raised
    or removed, or the month resets (UTC). Usage, billing, Connect and webhook deliveries are never
    blocked, so this call always works, even with the cap reached. A new cap applies within a minute.
    The cap covers the account and all its sub-workspaces; the account owner is emailed at 80% and 100%
    of it. `0` allows no spend beyond the quota. Also settable in Dashboard → Billing.

    Args:
        body (SetUsageSpendCapBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SpendCap
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetUsageSpendCapBody,

) -> Response[Error | SpendCap]:
    """ Set the monthly spend cap

     Set, change or remove (`null`) the hard monthly cap on what the account spends on requests beyond
    its plan's included quota (billed from credits at $1 per 1,000 requests). Once this month's overage
    spend reaches the cap, requests past the quota get `402 spend_cap_reached` until the cap is raised
    or removed, or the month resets (UTC). Usage, billing, Connect and webhook deliveries are never
    blocked, so this call always works, even with the cap reached. A new cap applies within a minute.
    The cap covers the account and all its sub-workspaces; the account owner is emailed at 80% and 100%
    of it. `0` allows no spend beyond the quota. Also settable in Dashboard → Billing.

    Args:
        body (SetUsageSpendCapBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SpendCap]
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
    body: SetUsageSpendCapBody,

) -> Error | SpendCap | None:
    """ Set the monthly spend cap

     Set, change or remove (`null`) the hard monthly cap on what the account spends on requests beyond
    its plan's included quota (billed from credits at $1 per 1,000 requests). Once this month's overage
    spend reaches the cap, requests past the quota get `402 spend_cap_reached` until the cap is raised
    or removed, or the month resets (UTC). Usage, billing, Connect and webhook deliveries are never
    blocked, so this call always works, even with the cap reached. A new cap applies within a minute.
    The cap covers the account and all its sub-workspaces; the account owner is emailed at 80% and 100%
    of it. `0` allows no spend beyond the quota. Also settable in Dashboard → Billing.

    Args:
        body (SetUsageSpendCapBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SpendCap
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
