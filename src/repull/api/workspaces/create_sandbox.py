from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_sandbox_response_200 import CreateSandboxResponse200
from ...models.create_sandbox_response_201 import CreateSandboxResponse201
from ...models.error import Error
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandbox",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreateSandboxResponse200 | CreateSandboxResponse201 | Error | None:
    if response.status_code == 200:
        response_200 = CreateSandboxResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = CreateSandboxResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreateSandboxResponse200 | CreateSandboxResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[CreateSandboxResponse200 | CreateSandboxResponse201 | Error]:
    """ Open a demo sandbox

     Opens a demo sandbox for this workspace, so you (or your coding agent) can build before connecting a
    real account: three listings with a year of calendar, about 190 reservations with guests,
    conversations and messages, reviews, inquiries and payouts, all made up. Returns the existing
    sandbox when there is one (200), so calling it again is safe; a new one is 201. Read it with your
    own API key plus `X-Workspace-Id: <workspaceId>`. It is read-only: every write is refused with `403
    sandbox_read_only`, which names the real connect step, and every response from it carries `isDemo:
    true` and the `X-Repull-Demo: true` header. A sandbox is not a sub-workspace: it is not on your plan
    and its listings are never billed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateSandboxResponse200 | CreateSandboxResponse201 | Error]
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

) -> CreateSandboxResponse200 | CreateSandboxResponse201 | Error | None:
    """ Open a demo sandbox

     Opens a demo sandbox for this workspace, so you (or your coding agent) can build before connecting a
    real account: three listings with a year of calendar, about 190 reservations with guests,
    conversations and messages, reviews, inquiries and payouts, all made up. Returns the existing
    sandbox when there is one (200), so calling it again is safe; a new one is 201. Read it with your
    own API key plus `X-Workspace-Id: <workspaceId>`. It is read-only: every write is refused with `403
    sandbox_read_only`, which names the real connect step, and every response from it carries `isDemo:
    true` and the `X-Repull-Demo: true` header. A sandbox is not a sub-workspace: it is not on your plan
    and its listings are never billed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateSandboxResponse200 | CreateSandboxResponse201 | Error
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[CreateSandboxResponse200 | CreateSandboxResponse201 | Error]:
    """ Open a demo sandbox

     Opens a demo sandbox for this workspace, so you (or your coding agent) can build before connecting a
    real account: three listings with a year of calendar, about 190 reservations with guests,
    conversations and messages, reviews, inquiries and payouts, all made up. Returns the existing
    sandbox when there is one (200), so calling it again is safe; a new one is 201. Read it with your
    own API key plus `X-Workspace-Id: <workspaceId>`. It is read-only: every write is refused with `403
    sandbox_read_only`, which names the real connect step, and every response from it carries `isDemo:
    true` and the `X-Repull-Demo: true` header. A sandbox is not a sub-workspace: it is not on your plan
    and its listings are never billed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateSandboxResponse200 | CreateSandboxResponse201 | Error]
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

) -> CreateSandboxResponse200 | CreateSandboxResponse201 | Error | None:
    """ Open a demo sandbox

     Opens a demo sandbox for this workspace, so you (or your coding agent) can build before connecting a
    real account: three listings with a year of calendar, about 190 reservations with guests,
    conversations and messages, reviews, inquiries and payouts, all made up. Returns the existing
    sandbox when there is one (200), so calling it again is safe; a new one is 201. Read it with your
    own API key plus `X-Workspace-Id: <workspaceId>`. It is read-only: every write is refused with `403
    sandbox_read_only`, which names the real connect step, and every response from it carries `isDemo:
    true` and the `X-Repull-Demo: true` header. A sandbox is not a sub-workspace: it is not on your plan
    and its listings are never billed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateSandboxResponse200 | CreateSandboxResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
