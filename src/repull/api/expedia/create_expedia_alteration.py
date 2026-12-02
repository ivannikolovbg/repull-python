from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_expedia_alteration_body import CreateExpediaAlterationBody
from ...models.create_expedia_alteration_response_201 import CreateExpediaAlterationResponse201
from ...models.create_expedia_alteration_response_202 import CreateExpediaAlterationResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateExpediaAlterationBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/expedia/alterations",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error | None:
    if response.status_code == 201:
        response_201 = CreateExpediaAlterationResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 202:
        response_202 = CreateExpediaAlterationResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateExpediaAlterationBody,
    wait: bool | Unset = UNSET,

) -> Response[CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error]:
    r""" Change an Expedia booking's dates

     Same number of nights: Expedia moves the stay (it rebooks under a new number, which the reservation
    follows) at once — no preview. A shorter range inside the stay: Expedia's \"remove nights\" with a
    refund (`reason` required; `preview: true` for the review step; allowed from check-in day). Guests
    and price are not changeable by the host on Expedia.

    Args:
        wait (bool | Unset):
        body (CreateExpediaAlterationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
wait=wait,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateExpediaAlterationBody,
    wait: bool | Unset = UNSET,

) -> CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error | None:
    r""" Change an Expedia booking's dates

     Same number of nights: Expedia moves the stay (it rebooks under a new number, which the reservation
    follows) at once — no preview. A shorter range inside the stay: Expedia's \"remove nights\" with a
    refund (`reason` required; `preview: true` for the review step; allowed from check-in day). Guests
    and price are not changeable by the host on Expedia.

    Args:
        wait (bool | Unset):
        body (CreateExpediaAlterationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error
     """


    return sync_detailed(
        client=client,
body=body,
wait=wait,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateExpediaAlterationBody,
    wait: bool | Unset = UNSET,

) -> Response[CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error]:
    r""" Change an Expedia booking's dates

     Same number of nights: Expedia moves the stay (it rebooks under a new number, which the reservation
    follows) at once — no preview. A shorter range inside the stay: Expedia's \"remove nights\" with a
    refund (`reason` required; `preview: true` for the review step; allowed from check-in day). Guests
    and price are not changeable by the host on Expedia.

    Args:
        wait (bool | Unset):
        body (CreateExpediaAlterationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
wait=wait,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateExpediaAlterationBody,
    wait: bool | Unset = UNSET,

) -> CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error | None:
    r""" Change an Expedia booking's dates

     Same number of nights: Expedia moves the stay (it rebooks under a new number, which the reservation
    follows) at once — no preview. A shorter range inside the stay: Expedia's \"remove nights\" with a
    refund (`reason` required; `preview: true` for the review step; allowed from check-in day). Guests
    and price are not changeable by the host on Expedia.

    Args:
        wait (bool | Unset):
        body (CreateExpediaAlterationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateExpediaAlterationResponse201 | CreateExpediaAlterationResponse202 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
wait=wait,

    )).parsed
