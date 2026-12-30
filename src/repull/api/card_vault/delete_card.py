from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_card_response_200 import DeleteCardResponse200
from ...models.error import Error
from typing import cast



def _get_kwargs(
    token: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/cards/{token}".format(token=quote(str(token), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DeleteCardResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteCardResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())



        return response_410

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DeleteCardResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[DeleteCardResponse200 | Error]:
    r""" Delete a vaulted card

     Wipes the card's number and security code from storage. The masked card stays (`status:
    \"deleted\"`), the reservation's `card.status` becomes `deleted`, and `reservation.card.deleted`
    fires. Reveal links already issued stop working. A second delete answers `410 card_deleted`. Free.
    Cards are also deleted automatically `deleteAfterDays` after check-out (`PATCH
    /v1/workspace/settings`).

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteCardResponse200 | Error]
     """


    kwargs = _get_kwargs(
        token=token,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,

) -> DeleteCardResponse200 | Error | None:
    r""" Delete a vaulted card

     Wipes the card's number and security code from storage. The masked card stays (`status:
    \"deleted\"`), the reservation's `card.status` becomes `deleted`, and `reservation.card.deleted`
    fires. Reveal links already issued stop working. A second delete answers `410 card_deleted`. Free.
    Cards are also deleted automatically `deleteAfterDays` after check-out (`PATCH
    /v1/workspace/settings`).

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteCardResponse200 | Error
     """


    return sync_detailed(
        token=token,
client=client,

    ).parsed

async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[DeleteCardResponse200 | Error]:
    r""" Delete a vaulted card

     Wipes the card's number and security code from storage. The masked card stays (`status:
    \"deleted\"`), the reservation's `card.status` becomes `deleted`, and `reservation.card.deleted`
    fires. Reveal links already issued stop working. A second delete answers `410 card_deleted`. Free.
    Cards are also deleted automatically `deleteAfterDays` after check-out (`PATCH
    /v1/workspace/settings`).

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteCardResponse200 | Error]
     """


    kwargs = _get_kwargs(
        token=token,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,

) -> DeleteCardResponse200 | Error | None:
    r""" Delete a vaulted card

     Wipes the card's number and security code from storage. The masked card stays (`status:
    \"deleted\"`), the reservation's `card.status` becomes `deleted`, and `reservation.card.deleted`
    fires. Reveal links already issued stop working. A second delete answers `410 card_deleted`. Free.
    Cards are also deleted automatically `deleteAfterDays` after check-out (`PATCH
    /v1/workspace/settings`).

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteCardResponse200 | Error
     """


    return (await asyncio_detailed(
        token=token,
client=client,

    )).parsed
