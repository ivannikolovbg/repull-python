from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_cards_response_200 import ListCardsResponse200
from ...models.list_cards_status import ListCardsStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    reservation_id: int | Unset = UNSET,
    status: ListCardsStatus | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["reservationId"] = reservation_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["limit"] = limit

    params["cursor"] = cursor


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/cards",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListCardsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListCardsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListCardsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    reservation_id: int | Unset = UNSET,
    status: ListCardsStatus | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> Response[Error | ListCardsResponse200]:
    """ List vaulted cards

     The cards in this workspace's card vault, newest first, masked (never a number or security code).
    Filter by `reservationId` or `status`. Every reservation also carries its card as `card`. Needs the
    card vault on (`403 card_vault_disabled` otherwise).

    Args:
        reservation_id (int | Unset):
        status (ListCardsStatus | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCardsResponse200]
     """


    kwargs = _get_kwargs(
        reservation_id=reservation_id,
status=status,
limit=limit,
cursor=cursor,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    reservation_id: int | Unset = UNSET,
    status: ListCardsStatus | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> Error | ListCardsResponse200 | None:
    """ List vaulted cards

     The cards in this workspace's card vault, newest first, masked (never a number or security code).
    Filter by `reservationId` or `status`. Every reservation also carries its card as `card`. Needs the
    card vault on (`403 card_vault_disabled` otherwise).

    Args:
        reservation_id (int | Unset):
        status (ListCardsStatus | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCardsResponse200
     """


    return sync_detailed(
        client=client,
reservation_id=reservation_id,
status=status,
limit=limit,
cursor=cursor,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    reservation_id: int | Unset = UNSET,
    status: ListCardsStatus | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> Response[Error | ListCardsResponse200]:
    """ List vaulted cards

     The cards in this workspace's card vault, newest first, masked (never a number or security code).
    Filter by `reservationId` or `status`. Every reservation also carries its card as `card`. Needs the
    card vault on (`403 card_vault_disabled` otherwise).

    Args:
        reservation_id (int | Unset):
        status (ListCardsStatus | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCardsResponse200]
     """


    kwargs = _get_kwargs(
        reservation_id=reservation_id,
status=status,
limit=limit,
cursor=cursor,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    reservation_id: int | Unset = UNSET,
    status: ListCardsStatus | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> Error | ListCardsResponse200 | None:
    """ List vaulted cards

     The cards in this workspace's card vault, newest first, masked (never a number or security code).
    Filter by `reservationId` or `status`. Every reservation also carries its card as `card`. Needs the
    card vault on (`403 card_vault_disabled` otherwise).

    Args:
        reservation_id (int | Unset):
        status (ListCardsStatus | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCardsResponse200
     """


    return (await asyncio_detailed(
        client=client,
reservation_id=reservation_id,
status=status,
limit=limit,
cursor=cursor,

    )).parsed
