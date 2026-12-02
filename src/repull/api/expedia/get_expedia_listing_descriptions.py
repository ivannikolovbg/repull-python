from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_expedia_listing_descriptions_response_200 import GetExpediaListingDescriptionsResponse200
from ...models.get_expedia_listing_descriptions_response_202 import GetExpediaListingDescriptionsResponse202
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/expedia/listings/{id}/descriptions".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202 | None:
    if response.status_code == 200:
        response_200 = GetExpediaListingDescriptionsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = GetExpediaListingDescriptionsResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202]:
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

) -> Response[Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202]:
    """ Descriptions (not editable on Expedia)

     Always `422 not_editable_on_expedia`: Expedia writes the property description itself; Partner
    Central has no description field.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202 | None:
    """ Descriptions (not editable on Expedia)

     Always `422 not_editable_on_expedia`: Expedia writes the property description itself; Partner
    Central has no description field.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202]:
    """ Descriptions (not editable on Expedia)

     Always `422 not_editable_on_expedia`: Expedia writes the property description itself; Partner
    Central has no description field.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202 | None:
    """ Descriptions (not editable on Expedia)

     Always `422 not_editable_on_expedia`: Expedia writes the property description itself; Partner
    Central has no description field.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExpediaListingDescriptionsResponse200 | GetExpediaListingDescriptionsResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
