from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_expedia_property_response_200 import GetExpediaPropertyResponse200
from typing import cast



def _get_kwargs(
    property_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/expedia/properties/{property_id}".format(property_id=quote(str(property_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetExpediaPropertyResponse200 | None:
    if response.status_code == 200:
        response_200 = GetExpediaPropertyResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetExpediaPropertyResponse200]:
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

) -> Response[Error | GetExpediaPropertyResponse200]:
    """ Get an Expedia property

     The property with its room types, rate plans, unit counts and the listings mapped to each room type.

    Args:
        property_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExpediaPropertyResponse200]
     """


    kwargs = _get_kwargs(
        property_id=property_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetExpediaPropertyResponse200 | None:
    """ Get an Expedia property

     The property with its room types, rate plans, unit counts and the listings mapped to each room type.

    Args:
        property_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExpediaPropertyResponse200
     """


    return sync_detailed(
        property_id=property_id,
client=client,

    ).parsed

async def asyncio_detailed(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetExpediaPropertyResponse200]:
    """ Get an Expedia property

     The property with its room types, rate plans, unit counts and the listings mapped to each room type.

    Args:
        property_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExpediaPropertyResponse200]
     """


    kwargs = _get_kwargs(
        property_id=property_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetExpediaPropertyResponse200 | None:
    """ Get an Expedia property

     The property with its room types, rate plans, unit counts and the listings mapped to each room type.

    Args:
        property_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExpediaPropertyResponse200
     """


    return (await asyncio_detailed(
        property_id=property_id,
client=client,

    )).parsed
