from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_expedia_login_status_response_200 import GetExpediaLoginStatusResponse200
from typing import cast



def _get_kwargs(
    *,
    session_id: str,
    account_id: int,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["sessionId"] = session_id

    params["accountId"] = account_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/connect/expedia-login/status",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> GetExpediaLoginStatusResponse200 | None:
    if response.status_code == 200:
        response_200 = GetExpediaLoginStatusResponse200.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[GetExpediaLoginStatusResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    session_id: str,
    account_id: int,

) -> Response[GetExpediaLoginStatusResponse200]:
    """ Expedia sign-in status

     Live state of an Expedia sign-in started with `POST /v1/connect/expedia-login/session`. `needsCode:
    true` means Expedia sent a code: the sign-in code it emails to the login (`codeKind: sign_in`,
    status `awaiting_otp`), or a step-up verification code by text or email (`codeKind: mfa`, status
    `awaiting_mfa`, `codeSentTo` / `codeChannel` say where). Send it to `POST /v1/connect/expedia-
    login/code`. On `active` the session moves to unit mapping (`awaitingMapping: true`), or completes
    when it was opened with `mapping: api` (`completed: true`); the connection is then
    `expedia:{accountId}` on `GET /v1/connect`.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        session_id (str):
        account_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetExpediaLoginStatusResponse200]
     """


    kwargs = _get_kwargs(
        session_id=session_id,
account_id=account_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    session_id: str,
    account_id: int,

) -> GetExpediaLoginStatusResponse200 | None:
    """ Expedia sign-in status

     Live state of an Expedia sign-in started with `POST /v1/connect/expedia-login/session`. `needsCode:
    true` means Expedia sent a code: the sign-in code it emails to the login (`codeKind: sign_in`,
    status `awaiting_otp`), or a step-up verification code by text or email (`codeKind: mfa`, status
    `awaiting_mfa`, `codeSentTo` / `codeChannel` say where). Send it to `POST /v1/connect/expedia-
    login/code`. On `active` the session moves to unit mapping (`awaitingMapping: true`), or completes
    when it was opened with `mapping: api` (`completed: true`); the connection is then
    `expedia:{accountId}` on `GET /v1/connect`.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        session_id (str):
        account_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetExpediaLoginStatusResponse200
     """


    return sync_detailed(
        client=client,
session_id=session_id,
account_id=account_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    session_id: str,
    account_id: int,

) -> Response[GetExpediaLoginStatusResponse200]:
    """ Expedia sign-in status

     Live state of an Expedia sign-in started with `POST /v1/connect/expedia-login/session`. `needsCode:
    true` means Expedia sent a code: the sign-in code it emails to the login (`codeKind: sign_in`,
    status `awaiting_otp`), or a step-up verification code by text or email (`codeKind: mfa`, status
    `awaiting_mfa`, `codeSentTo` / `codeChannel` say where). Send it to `POST /v1/connect/expedia-
    login/code`. On `active` the session moves to unit mapping (`awaitingMapping: true`), or completes
    when it was opened with `mapping: api` (`completed: true`); the connection is then
    `expedia:{accountId}` on `GET /v1/connect`.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        session_id (str):
        account_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetExpediaLoginStatusResponse200]
     """


    kwargs = _get_kwargs(
        session_id=session_id,
account_id=account_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    session_id: str,
    account_id: int,

) -> GetExpediaLoginStatusResponse200 | None:
    """ Expedia sign-in status

     Live state of an Expedia sign-in started with `POST /v1/connect/expedia-login/session`. `needsCode:
    true` means Expedia sent a code: the sign-in code it emails to the login (`codeKind: sign_in`,
    status `awaiting_otp`), or a step-up verification code by text or email (`codeKind: mfa`, status
    `awaiting_mfa`, `codeSentTo` / `codeChannel` say where). Send it to `POST /v1/connect/expedia-
    login/code`. On `active` the session moves to unit mapping (`awaitingMapping: true`), or completes
    when it was opened with `mapping: api` (`completed: true`); the connection is then
    `expedia:{accountId}` on `GET /v1/connect`.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        session_id (str):
        account_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetExpediaLoginStatusResponse200
     """


    return (await asyncio_detailed(
        client=client,
session_id=session_id,
account_id=account_id,

    )).parsed
