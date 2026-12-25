from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/airbnb/reviews",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error]:
    r""" Respond to / submit Airbnb review (legacy)

     Legacy action-based shape. Body `{ action: \"respond\"|\"submit\", reviewId, response?, review? }`.
    Kept for backwards compatibility — prefer `POST /v1/reviews/{id}/guest-review` (review a guest) and
    `POST /v1/reviews/{id}/reply` (reply) for new integrations.

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    r""" Respond to / submit Airbnb review (legacy)

     Legacy action-based shape. Body `{ action: \"respond\"|\"submit\", reviewId, response?, review? }`.
    Kept for backwards compatibility — prefer `POST /v1/reviews/{id}/guest-review` (review a guest) and
    `POST /v1/reviews/{id}/reply` (reply) for new integrations.

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error]:
    r""" Respond to / submit Airbnb review (legacy)

     Legacy action-based shape. Body `{ action: \"respond\"|\"submit\", reviewId, response?, review? }`.
    Kept for backwards compatibility — prefer `POST /v1/reviews/{id}/guest-review` (review a guest) and
    `POST /v1/reviews/{id}/reply` (reply) for new integrations.

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    r""" Respond to / submit Airbnb review (legacy)

     Legacy action-based shape. Body `{ action: \"respond\"|\"submit\", reviewId, response?, review? }`.
    Kept for backwards compatibility — prefer `POST /v1/reviews/{id}/guest-review` (review a guest) and
    `POST /v1/reviews/{id}/reply` (reply) for new integrations.

    Returns `403 listing_inactive` when the listing this resolves to is inactive. An inactive listing's
    data is kept, but it cannot be read or changed through the API until it is activated. Activating it
    imports anything it is missing, including its calendar.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
