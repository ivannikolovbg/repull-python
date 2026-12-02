from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_expedia_property_offline_body import SetExpediaPropertyOfflineBody
from ...models.set_expedia_property_offline_response_200 import SetExpediaPropertyOfflineResponse200
from ...models.set_expedia_property_offline_response_202 import SetExpediaPropertyOfflineResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    property_id: str,
    *,
    body: SetExpediaPropertyOfflineBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/expedia/properties/{property_id}/offline".format(property_id=quote(str(property_id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202 | None:
    if response.status_code == 200:
        response_200 = SetExpediaPropertyOfflineResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = SetExpediaPropertyOfflineResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaPropertyOfflineBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202]:
    """ Close the property's room types

     Closes the room types (default: all) in Partner Central for two years (or `start`–`end`) — Partner
    Central's open/close rooms. Rates, restrictions and units are left alone; POST …/online reopens
    them.

    Args:
        property_id (str):
        wait (bool | Unset):
        body (SetExpediaPropertyOfflineBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
body=body,
wait=wait,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaPropertyOfflineBody,
    wait: bool | Unset = UNSET,

) -> Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202 | None:
    """ Close the property's room types

     Closes the room types (default: all) in Partner Central for two years (or `start`–`end`) — Partner
    Central's open/close rooms. Rates, restrictions and units are left alone; POST …/online reopens
    them.

    Args:
        property_id (str):
        wait (bool | Unset):
        body (SetExpediaPropertyOfflineBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202
     """


    return sync_detailed(
        property_id=property_id,
client=client,
body=body,
wait=wait,

    ).parsed

async def asyncio_detailed(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaPropertyOfflineBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202]:
    """ Close the property's room types

     Closes the room types (default: all) in Partner Central for two years (or `start`–`end`) — Partner
    Central's open/close rooms. Rates, restrictions and units are left alone; POST …/online reopens
    them.

    Args:
        property_id (str):
        wait (bool | Unset):
        body (SetExpediaPropertyOfflineBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
body=body,
wait=wait,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaPropertyOfflineBody,
    wait: bool | Unset = UNSET,

) -> Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202 | None:
    """ Close the property's room types

     Closes the room types (default: all) in Partner Central for two years (or `start`–`end`) — Partner
    Central's open/close rooms. Rates, restrictions and units are left alone; POST …/online reopens
    them.

    Args:
        property_id (str):
        wait (bool | Unset):
        body (SetExpediaPropertyOfflineBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetExpediaPropertyOfflineResponse200 | SetExpediaPropertyOfflineResponse202
     """


    return (await asyncio_detailed(
        property_id=property_id,
client=client,
body=body,
wait=wait,

    )).parsed
