from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_channel_logins_health_response_200 import GetChannelLoginsHealthResponse200
from ...models.get_channel_logins_health_response_503 import GetChannelLoginsHealthResponse503
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/health/channel-logins",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503 | None:
    if response.status_code == 200:
        response_200 = GetChannelLoginsHealthResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 503:
        response_503 = GetChannelLoginsHealthResponse503.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503]:
    """ Channel sign-in health

     Component-level probe for hosts signing in to Vrbo and Booking.com through Repull, from real sign-in
    attempts in the last 60 minutes. Returns 503 when a sign-in stopped on a screen the connector does
    not recognise, or when sign-ins failing on Repull's or the channel's side reach 3 accounts or 30% of
    attempts (with at least 3 attempts). Wrong passwords and wrong or expired codes never count. Counts
    only — no account data. No auth required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503]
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

) -> GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503 | None:
    """ Channel sign-in health

     Component-level probe for hosts signing in to Vrbo and Booking.com through Repull, from real sign-in
    attempts in the last 60 minutes. Returns 503 when a sign-in stopped on a screen the connector does
    not recognise, or when sign-ins failing on Repull's or the channel's side reach 3 accounts or 30% of
    attempts (with at least 3 attempts). Wrong passwords and wrong or expired codes never count. Counts
    only — no account data. No auth required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503]:
    """ Channel sign-in health

     Component-level probe for hosts signing in to Vrbo and Booking.com through Repull, from real sign-in
    attempts in the last 60 minutes. Returns 503 when a sign-in stopped on a screen the connector does
    not recognise, or when sign-ins failing on Repull's or the channel's side reach 3 accounts or 30% of
    attempts (with at least 3 attempts). Wrong passwords and wrong or expired codes never count. Counts
    only — no account data. No auth required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503]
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

) -> GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503 | None:
    """ Channel sign-in health

     Component-level probe for hosts signing in to Vrbo and Booking.com through Repull, from real sign-in
    attempts in the last 60 minutes. Returns 503 when a sign-in stopped on a screen the connector does
    not recognise, or when sign-ins failing on Repull's or the channel's side reach 3 accounts or 30% of
    attempts (with at least 3 attempts). Wrong passwords and wrong or expired codes never count. Counts
    only — no account data. No auth required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetChannelLoginsHealthResponse200 | GetChannelLoginsHealthResponse503
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
