from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_expedia_listing_connectivity_body import UpdateExpediaListingConnectivityBody
from ...models.update_expedia_listing_connectivity_response_200 import UpdateExpediaListingConnectivityResponse200
from ...models.update_expedia_listing_connectivity_response_202 import UpdateExpediaListingConnectivityResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateExpediaListingConnectivityBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/expedia/listings/{id}/connectivity".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202 | None:
    if response.status_code == 200:
        response_200 = UpdateExpediaListingConnectivityResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = UpdateExpediaListingConnectivityResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateExpediaListingConnectivityBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202]:
    """ Turn Rate Auto-Renewal off or on

     Partner Central's Rates and inventory → Auto renewal for the listing's Expedia property:
    `rateAutoRenewal: false` stops Expedia extending the rates and availability by itself (what you want
    while Repull pushes the calendar), `true` turns it back on. Read back from Partner Central before
    answering; already at that value → `changed: false` and nothing is sent. Works whether or not Repull
    manages the property's rates. The channel manager connection and automatic rate match are read only.

    Args:
        id (int):
        wait (bool | Unset):
        body (UpdateExpediaListingConnectivityBody):  Example: {'rateAutoRenewal': False}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
wait=wait,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateExpediaListingConnectivityBody,
    wait: bool | Unset = UNSET,

) -> Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202 | None:
    """ Turn Rate Auto-Renewal off or on

     Partner Central's Rates and inventory → Auto renewal for the listing's Expedia property:
    `rateAutoRenewal: false` stops Expedia extending the rates and availability by itself (what you want
    while Repull pushes the calendar), `true` turns it back on. Read back from Partner Central before
    answering; already at that value → `changed: false` and nothing is sent. Works whether or not Repull
    manages the property's rates. The channel manager connection and automatic rate match are read only.

    Args:
        id (int):
        wait (bool | Unset):
        body (UpdateExpediaListingConnectivityBody):  Example: {'rateAutoRenewal': False}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
wait=wait,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateExpediaListingConnectivityBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202]:
    """ Turn Rate Auto-Renewal off or on

     Partner Central's Rates and inventory → Auto renewal for the listing's Expedia property:
    `rateAutoRenewal: false` stops Expedia extending the rates and availability by itself (what you want
    while Repull pushes the calendar), `true` turns it back on. Read back from Partner Central before
    answering; already at that value → `changed: false` and nothing is sent. Works whether or not Repull
    manages the property's rates. The channel manager connection and automatic rate match are read only.

    Args:
        id (int):
        wait (bool | Unset):
        body (UpdateExpediaListingConnectivityBody):  Example: {'rateAutoRenewal': False}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
wait=wait,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateExpediaListingConnectivityBody,
    wait: bool | Unset = UNSET,

) -> Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202 | None:
    """ Turn Rate Auto-Renewal off or on

     Partner Central's Rates and inventory → Auto renewal for the listing's Expedia property:
    `rateAutoRenewal: false` stops Expedia extending the rates and availability by itself (what you want
    while Repull pushes the calendar), `true` turns it back on. Read back from Partner Central before
    answering; already at that value → `changed: false` and nothing is sent. Works whether or not Repull
    manages the property's rates. The channel manager connection and automatic rate match are read only.

    Args:
        id (int):
        wait (bool | Unset):
        body (UpdateExpediaListingConnectivityBody):  Example: {'rateAutoRenewal': False}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateExpediaListingConnectivityResponse200 | UpdateExpediaListingConnectivityResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
wait=wait,

    )).parsed
