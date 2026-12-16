from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.vrbo_reservation_list_response import VrboReservationListResponse
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    include_total: bool | Unset = True,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params["offset"] = offset

    params["limit"] = limit

    params["include_total"] = include_total


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/vrbo/reservations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> VrboReservationListResponse | None:
    if response.status_code == 200:
        response_200 = VrboReservationListResponse.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[VrboReservationListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    include_total: bool | Unset = True,

) -> Response[VrboReservationListResponse]:
    """ List VRBO reservations

     **Deprecated** — use `GET /v1/reservations?platform=vrbo`, which does the same for every channel.
    This endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the
    [migration guide](https://repull.dev/docs/channel-endpoints-migration#vrbo-reservations). It is
    removed only once no one calls it.

    Cursor-paginated list of Vrbo reservations imported from the host's connected Vrbo account (host
    sign-in, beta). The full normalised record — guest, price breakdown, policy — is on `GET
    /v1/reservations?platform=vrbo`. `?offset=` is accepted as a first-class alias for `?cursor=`
    (mutually exclusive; offset capped at 10000).

    Reservations on inactive listings are left out (counts and cursors included); they keep syncing and
    reappear once the listing is activated.

    Args:
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VrboReservationListResponse]
     """


    kwargs = _get_kwargs(
        cursor=cursor,
offset=offset,
limit=limit,
include_total=include_total,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    include_total: bool | Unset = True,

) -> VrboReservationListResponse | None:
    """ List VRBO reservations

     **Deprecated** — use `GET /v1/reservations?platform=vrbo`, which does the same for every channel.
    This endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the
    [migration guide](https://repull.dev/docs/channel-endpoints-migration#vrbo-reservations). It is
    removed only once no one calls it.

    Cursor-paginated list of Vrbo reservations imported from the host's connected Vrbo account (host
    sign-in, beta). The full normalised record — guest, price breakdown, policy — is on `GET
    /v1/reservations?platform=vrbo`. `?offset=` is accepted as a first-class alias for `?cursor=`
    (mutually exclusive; offset capped at 10000).

    Reservations on inactive listings are left out (counts and cursors included); they keep syncing and
    reappear once the listing is activated.

    Args:
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VrboReservationListResponse
     """


    return sync_detailed(
        client=client,
cursor=cursor,
offset=offset,
limit=limit,
include_total=include_total,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    include_total: bool | Unset = True,

) -> Response[VrboReservationListResponse]:
    """ List VRBO reservations

     **Deprecated** — use `GET /v1/reservations?platform=vrbo`, which does the same for every channel.
    This endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the
    [migration guide](https://repull.dev/docs/channel-endpoints-migration#vrbo-reservations). It is
    removed only once no one calls it.

    Cursor-paginated list of Vrbo reservations imported from the host's connected Vrbo account (host
    sign-in, beta). The full normalised record — guest, price breakdown, policy — is on `GET
    /v1/reservations?platform=vrbo`. `?offset=` is accepted as a first-class alias for `?cursor=`
    (mutually exclusive; offset capped at 10000).

    Reservations on inactive listings are left out (counts and cursors included); they keep syncing and
    reappear once the listing is activated.

    Args:
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VrboReservationListResponse]
     """


    kwargs = _get_kwargs(
        cursor=cursor,
offset=offset,
limit=limit,
include_total=include_total,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    include_total: bool | Unset = True,

) -> VrboReservationListResponse | None:
    """ List VRBO reservations

     **Deprecated** — use `GET /v1/reservations?platform=vrbo`, which does the same for every channel.
    This endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the
    [migration guide](https://repull.dev/docs/channel-endpoints-migration#vrbo-reservations). It is
    removed only once no one calls it.

    Cursor-paginated list of Vrbo reservations imported from the host's connected Vrbo account (host
    sign-in, beta). The full normalised record — guest, price breakdown, policy — is on `GET
    /v1/reservations?platform=vrbo`. `?offset=` is accepted as a first-class alias for `?cursor=`
    (mutually exclusive; offset capped at 10000).

    Reservations on inactive listings are left out (counts and cursors included); they keep syncing and
    reappear once the listing is activated.

    Args:
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.
        include_total (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VrboReservationListResponse
     """


    return (await asyncio_detailed(
        client=client,
cursor=cursor,
offset=offset,
limit=limit,
include_total=include_total,

    )).parsed
