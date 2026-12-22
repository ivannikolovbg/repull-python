from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_billing_include import GetBillingInclude
from ...models.get_billing_response_200 import GetBillingResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    include: GetBillingInclude | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include.value

    params["include"] = json_include


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/billing",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> GetBillingResponse200 | None:
    if response.status_code == 200:
        response_200 = GetBillingResponse200.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[GetBillingResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    include: GetBillingInclude | Unset = UNSET,

) -> Response[GetBillingResponse200]:
    """ Get plan and usage

     The workspace's plan, its request limits, usage this period, where the owner manages the plan, and
    what the plan counts: `billingUnit` says whether the workspace is billed per listing or per room,
    and `billable` gives the count in that unit. `billable.ota` and `billable.pms` split that count into
    channel-connected and PMS-only listings. Add `?include=listings` to see each billable listing, its
    rooms and how it is connected. Same numbers as `GET /v1/usage/tier`.

    Args:
        include (GetBillingInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetBillingResponse200]
     """


    kwargs = _get_kwargs(
        include=include,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    include: GetBillingInclude | Unset = UNSET,

) -> GetBillingResponse200 | None:
    """ Get plan and usage

     The workspace's plan, its request limits, usage this period, where the owner manages the plan, and
    what the plan counts: `billingUnit` says whether the workspace is billed per listing or per room,
    and `billable` gives the count in that unit. `billable.ota` and `billable.pms` split that count into
    channel-connected and PMS-only listings. Add `?include=listings` to see each billable listing, its
    rooms and how it is connected. Same numbers as `GET /v1/usage/tier`.

    Args:
        include (GetBillingInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetBillingResponse200
     """


    return sync_detailed(
        client=client,
include=include,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    include: GetBillingInclude | Unset = UNSET,

) -> Response[GetBillingResponse200]:
    """ Get plan and usage

     The workspace's plan, its request limits, usage this period, where the owner manages the plan, and
    what the plan counts: `billingUnit` says whether the workspace is billed per listing or per room,
    and `billable` gives the count in that unit. `billable.ota` and `billable.pms` split that count into
    channel-connected and PMS-only listings. Add `?include=listings` to see each billable listing, its
    rooms and how it is connected. Same numbers as `GET /v1/usage/tier`.

    Args:
        include (GetBillingInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetBillingResponse200]
     """


    kwargs = _get_kwargs(
        include=include,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    include: GetBillingInclude | Unset = UNSET,

) -> GetBillingResponse200 | None:
    """ Get plan and usage

     The workspace's plan, its request limits, usage this period, where the owner manages the plan, and
    what the plan counts: `billingUnit` says whether the workspace is billed per listing or per room,
    and `billable` gives the count in that unit. `billable.ota` and `billable.pms` split that count into
    channel-connected and PMS-only listings. Add `?include=listings` to see each billable listing, its
    rooms and how it is connected. Same numbers as `GET /v1/usage/tier`.

    Args:
        include (GetBillingInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetBillingResponse200
     """


    return (await asyncio_detailed(
        client=client,
include=include,

    )).parsed
