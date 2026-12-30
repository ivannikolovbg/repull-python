from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reveal_card_body import RevealCardBody
from ...models.reveal_card_response_201 import RevealCardResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    token: str,
    *,
    body: RevealCardBody | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/cards/{token}/reveal".format(token=quote(str(token), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RevealCardResponse201 | None:
    if response.status_code == 201:
        response_201 = RevealCardResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())



        return response_402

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RevealCardResponse201]:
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
    body: RevealCardBody | Unset = UNSET,

) -> Response[Error | RevealCardResponse201]:
    r""" Create a one-time reveal link

     A single-use link, valid 10 minutes, to a page on `vault.repull.dev` that shows the card number,
    expiry, holder and — once per card — the security code. Open it in a browser (or an iframe) and
    press **Show card**; after that the link answers `410`. The API never returns the card number
    itself. Every reveal is logged (`GET /v1/cards/{token}` → `reveals`). Free. Optional body `{
    \"show\": [\"card\"] }` to leave the security code out (default `[\"card\", \"cvc\"]`).

    Args:
        token (str):
        body (RevealCardBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RevealCardResponse201]
     """


    kwargs = _get_kwargs(
        token=token,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevealCardBody | Unset = UNSET,

) -> Error | RevealCardResponse201 | None:
    r""" Create a one-time reveal link

     A single-use link, valid 10 minutes, to a page on `vault.repull.dev` that shows the card number,
    expiry, holder and — once per card — the security code. Open it in a browser (or an iframe) and
    press **Show card**; after that the link answers `410`. The API never returns the card number
    itself. Every reveal is logged (`GET /v1/cards/{token}` → `reveals`). Free. Optional body `{
    \"show\": [\"card\"] }` to leave the security code out (default `[\"card\", \"cvc\"]`).

    Args:
        token (str):
        body (RevealCardBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RevealCardResponse201
     """


    return sync_detailed(
        token=token,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevealCardBody | Unset = UNSET,

) -> Response[Error | RevealCardResponse201]:
    r""" Create a one-time reveal link

     A single-use link, valid 10 minutes, to a page on `vault.repull.dev` that shows the card number,
    expiry, holder and — once per card — the security code. Open it in a browser (or an iframe) and
    press **Show card**; after that the link answers `410`. The API never returns the card number
    itself. Every reveal is logged (`GET /v1/cards/{token}` → `reveals`). Free. Optional body `{
    \"show\": [\"card\"] }` to leave the security code out (default `[\"card\", \"cvc\"]`).

    Args:
        token (str):
        body (RevealCardBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RevealCardResponse201]
     """


    kwargs = _get_kwargs(
        token=token,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevealCardBody | Unset = UNSET,

) -> Error | RevealCardResponse201 | None:
    r""" Create a one-time reveal link

     A single-use link, valid 10 minutes, to a page on `vault.repull.dev` that shows the card number,
    expiry, holder and — once per card — the security code. Open it in a browser (or an iframe) and
    press **Show card**; after that the link answers `410`. The API never returns the card number
    itself. Every reveal is logged (`GET /v1/cards/{token}` → `reveals`). Free. Optional body `{
    \"show\": [\"card\"] }` to leave the security code out (default `[\"card\", \"cvc\"]`).

    Args:
        token (str):
        body (RevealCardBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RevealCardResponse201
     """


    return (await asyncio_detailed(
        token=token,
client=client,
body=body,

    )).parsed
