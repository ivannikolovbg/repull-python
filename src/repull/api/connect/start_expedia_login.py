from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.start_expedia_login_body import StartExpediaLoginBody
from ...models.start_expedia_login_response_201 import StartExpediaLoginResponse201
from typing import cast



def _get_kwargs(
    *,
    body: StartExpediaLoginBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/connect/expedia-login/session",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> StartExpediaLoginResponse201 | None:
    if response.status_code == 201:
        response_201 = StartExpediaLoginResponse201.from_dict(response.json())



        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[StartExpediaLoginResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StartExpediaLoginBody,

) -> Response[StartExpediaLoginResponse201]:
    """ Sign in with an Expedia Partner Central login

     Starts the sign-in with the host's Expedia Partner Central email and password. The login is kept
    encrypted and Repull signs in to Partner Central; poll `GET /v1/connect/expedia-login/status`. If
    Expedia emails a code, post it to `POST /v1/connect/expedia-login/code`.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        body (StartExpediaLoginBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StartExpediaLoginResponse201]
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
    body: StartExpediaLoginBody,

) -> StartExpediaLoginResponse201 | None:
    """ Sign in with an Expedia Partner Central login

     Starts the sign-in with the host's Expedia Partner Central email and password. The login is kept
    encrypted and Repull signs in to Partner Central; poll `GET /v1/connect/expedia-login/status`. If
    Expedia emails a code, post it to `POST /v1/connect/expedia-login/code`.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        body (StartExpediaLoginBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StartExpediaLoginResponse201
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StartExpediaLoginBody,

) -> Response[StartExpediaLoginResponse201]:
    """ Sign in with an Expedia Partner Central login

     Starts the sign-in with the host's Expedia Partner Central email and password. The login is kept
    encrypted and Repull signs in to Partner Central; poll `GET /v1/connect/expedia-login/status`. If
    Expedia emails a code, post it to `POST /v1/connect/expedia-login/code`.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        body (StartExpediaLoginBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StartExpediaLoginResponse201]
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
    body: StartExpediaLoginBody,

) -> StartExpediaLoginResponse201 | None:
    """ Sign in with an Expedia Partner Central login

     Starts the sign-in with the host's Expedia Partner Central email and password. The login is kept
    encrypted and Repull signs in to Partner Central; poll `GET /v1/connect/expedia-login/status`. If
    Expedia emails a code, post it to `POST /v1/connect/expedia-login/code`.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        body (StartExpediaLoginBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StartExpediaLoginResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
