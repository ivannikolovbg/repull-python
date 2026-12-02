from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.submit_expedia_login_code_body import SubmitExpediaLoginCodeBody
from ...models.submit_expedia_login_code_response_200 import SubmitExpediaLoginCodeResponse200
from typing import cast



def _get_kwargs(
    *,
    body: SubmitExpediaLoginCodeBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/connect/expedia-login/code",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SubmitExpediaLoginCodeResponse200 | None:
    if response.status_code == 200:
        response_200 = SubmitExpediaLoginCodeResponse200.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SubmitExpediaLoginCodeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubmitExpediaLoginCodeBody,

) -> Response[SubmitExpediaLoginCodeResponse200]:
    """ Submit the code Expedia sent

     Partner Central emails a 6-digit code the first time Repull signs in from a new device (status
    `awaiting_otp`), and can ask for a step-up verification code by text or email (status
    `awaiting_mfa`; `codeSentTo` on the status says where). Post either here.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        body (SubmitExpediaLoginCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubmitExpediaLoginCodeResponse200]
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
    body: SubmitExpediaLoginCodeBody,

) -> SubmitExpediaLoginCodeResponse200 | None:
    """ Submit the code Expedia sent

     Partner Central emails a 6-digit code the first time Repull signs in from a new device (status
    `awaiting_otp`), and can ask for a step-up verification code by text or email (status
    `awaiting_mfa`; `codeSentTo` on the status says where). Post either here.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        body (SubmitExpediaLoginCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubmitExpediaLoginCodeResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubmitExpediaLoginCodeBody,

) -> Response[SubmitExpediaLoginCodeResponse200]:
    """ Submit the code Expedia sent

     Partner Central emails a 6-digit code the first time Repull signs in from a new device (status
    `awaiting_otp`), and can ask for a step-up verification code by text or email (status
    `awaiting_mfa`; `codeSentTo` on the status says where). Post either here.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        body (SubmitExpediaLoginCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubmitExpediaLoginCodeResponse200]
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
    body: SubmitExpediaLoginCodeBody,

) -> SubmitExpediaLoginCodeResponse200 | None:
    """ Submit the code Expedia sent

     Partner Central emails a 6-digit code the first time Repull signs in from a new device (status
    `awaiting_otp`), and can ask for a step-up verification code by text or email (status
    `awaiting_mfa`; `codeSentTo` on the status says where). Post either here.

    Called by the hosted Connect page. No API key — the session ID is the capability token.

    Args:
        body (SubmitExpediaLoginCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubmitExpediaLoginCodeResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
