from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_tiket_property_response_200 import GetTiketPropertyResponse200
from ...models.get_tiket_property_status import GetTiketPropertyStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    status: GetTiketPropertyStatus | Unset = GetTiketPropertyStatus.ACTIVE,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/tiket/properties/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetTiketPropertyResponse200 | None:
    if response.status_code == 200:
        response_200 = GetTiketPropertyResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetTiketPropertyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    status: GetTiketPropertyStatus | Unset = GetTiketPropertyStatus.ACTIVE,

) -> Response[Error | GetTiketPropertyResponse200]:
    """ Get a tiket.com property

     One tiket.com property connected to this workspace, by Hotel ID — same shape as an entry of `GET
    /v1/channels/tiket/properties`. A property connected to another workspace returns the same `404` as
    one that does not exist.

    Args:
        id (str):
        status (GetTiketPropertyStatus | Unset):  Default: GetTiketPropertyStatus.ACTIVE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTiketPropertyResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
status=status,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    status: GetTiketPropertyStatus | Unset = GetTiketPropertyStatus.ACTIVE,

) -> Error | GetTiketPropertyResponse200 | None:
    """ Get a tiket.com property

     One tiket.com property connected to this workspace, by Hotel ID — same shape as an entry of `GET
    /v1/channels/tiket/properties`. A property connected to another workspace returns the same `404` as
    one that does not exist.

    Args:
        id (str):
        status (GetTiketPropertyStatus | Unset):  Default: GetTiketPropertyStatus.ACTIVE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTiketPropertyResponse200
     """


    return sync_detailed(
        id=id,
client=client,
status=status,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    status: GetTiketPropertyStatus | Unset = GetTiketPropertyStatus.ACTIVE,

) -> Response[Error | GetTiketPropertyResponse200]:
    """ Get a tiket.com property

     One tiket.com property connected to this workspace, by Hotel ID — same shape as an entry of `GET
    /v1/channels/tiket/properties`. A property connected to another workspace returns the same `404` as
    one that does not exist.

    Args:
        id (str):
        status (GetTiketPropertyStatus | Unset):  Default: GetTiketPropertyStatus.ACTIVE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTiketPropertyResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
status=status,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    status: GetTiketPropertyStatus | Unset = GetTiketPropertyStatus.ACTIVE,

) -> Error | GetTiketPropertyResponse200 | None:
    """ Get a tiket.com property

     One tiket.com property connected to this workspace, by Hotel ID — same shape as an entry of `GET
    /v1/channels/tiket/properties`. A property connected to another workspace returns the same `404` as
    one that does not exist.

    Args:
        id (str):
        status (GetTiketPropertyStatus | Unset):  Default: GetTiketPropertyStatus.ACTIVE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTiketPropertyResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
status=status,

    )).parsed
