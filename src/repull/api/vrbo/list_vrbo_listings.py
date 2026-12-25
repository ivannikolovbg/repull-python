from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_vrbo_listings_status import ListVrboListingsStatus
from ...types import UNSET, Unset



def _get_kwargs(
    *,
    status: ListVrboListingsStatus | Unset = ListVrboListingsStatus.ACTIVE,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/vrbo/listings",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ListVrboListingsStatus | Unset = ListVrboListingsStatus.ACTIVE,

) -> Response[Any]:
    """ List VRBO listings

     List the Vrbo units linked to this workspace's listings, from the host's connected Vrbo account
    (host sign-in, beta).

    Inactive listings are left out unless `?status=inactive|all` asks for them; they then come back with
    identity fields only (ids, `listingName`, `listingCity`, `status`, `inactiveReason`). They keep
    syncing and are complete again once activated.

    Args:
        status (ListVrboListingsStatus | Unset):  Default: ListVrboListingsStatus.ACTIVE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        status=status,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ListVrboListingsStatus | Unset = ListVrboListingsStatus.ACTIVE,

) -> Response[Any]:
    """ List VRBO listings

     List the Vrbo units linked to this workspace's listings, from the host's connected Vrbo account
    (host sign-in, beta).

    Inactive listings are left out unless `?status=inactive|all` asks for them; they then come back with
    identity fields only (ids, `listingName`, `listingCity`, `status`, `inactiveReason`). They keep
    syncing and are complete again once activated.

    Args:
        status (ListVrboListingsStatus | Unset):  Default: ListVrboListingsStatus.ACTIVE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        status=status,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

