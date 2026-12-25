from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_property_include import GetPropertyInclude
from ...models.get_property_response_200 import GetPropertyResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    include: GetPropertyInclude | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include.value

    params["include"] = json_include


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/properties/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetPropertyResponse200 | None:
    if response.status_code == 200:
        response_200 = GetPropertyResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetPropertyResponse200]:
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
    include: GetPropertyInclude | Unset = UNSET,

) -> Response[Error | GetPropertyResponse200]:
    """ Get property details (older name for /v1/listings/{id})

     **`/v1/properties` is the older name for `/v1/listings`** — the same listings, the same ids. It
    stays for existing integrations; new code should use `/v1/listings`, which is where create, content,
    publishing and markups live.

    Fetch a single property by Repull id. Property ids are workspace-scoped — an id from one workspace
    is not valid in another. 404 means the id does not exist OR belongs to a different workspace.

    **Optional expansions:** Pass `?include=amenities` to enrich the response with the property's
    amenities (sourced from the unified `listings_amenities` table). Returns `[]` when the property has
    no amenity rows. The default response stays lean; consumers must opt in.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):
        include (GetPropertyInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetPropertyResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
include=include,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: GetPropertyInclude | Unset = UNSET,

) -> Error | GetPropertyResponse200 | None:
    """ Get property details (older name for /v1/listings/{id})

     **`/v1/properties` is the older name for `/v1/listings`** — the same listings, the same ids. It
    stays for existing integrations; new code should use `/v1/listings`, which is where create, content,
    publishing and markups live.

    Fetch a single property by Repull id. Property ids are workspace-scoped — an id from one workspace
    is not valid in another. 404 means the id does not exist OR belongs to a different workspace.

    **Optional expansions:** Pass `?include=amenities` to enrich the response with the property's
    amenities (sourced from the unified `listings_amenities` table). Returns `[]` when the property has
    no amenity rows. The default response stays lean; consumers must opt in.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):
        include (GetPropertyInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetPropertyResponse200
     """


    return sync_detailed(
        id=id,
client=client,
include=include,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: GetPropertyInclude | Unset = UNSET,

) -> Response[Error | GetPropertyResponse200]:
    """ Get property details (older name for /v1/listings/{id})

     **`/v1/properties` is the older name for `/v1/listings`** — the same listings, the same ids. It
    stays for existing integrations; new code should use `/v1/listings`, which is where create, content,
    publishing and markups live.

    Fetch a single property by Repull id. Property ids are workspace-scoped — an id from one workspace
    is not valid in another. 404 means the id does not exist OR belongs to a different workspace.

    **Optional expansions:** Pass `?include=amenities` to enrich the response with the property's
    amenities (sourced from the unified `listings_amenities` table). Returns `[]` when the property has
    no amenity rows. The default response stays lean; consumers must opt in.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):
        include (GetPropertyInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetPropertyResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
include=include,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: GetPropertyInclude | Unset = UNSET,

) -> Error | GetPropertyResponse200 | None:
    """ Get property details (older name for /v1/listings/{id})

     **`/v1/properties` is the older name for `/v1/listings`** — the same listings, the same ids. It
    stays for existing integrations; new code should use `/v1/listings`, which is where create, content,
    publishing and markups live.

    Fetch a single property by Repull id. Property ids are workspace-scoped — an id from one workspace
    is not valid in another. 404 means the id does not exist OR belongs to a different workspace.

    **Optional expansions:** Pass `?include=amenities` to enrich the response with the property's
    amenities (sourced from the unified `listings_amenities` table). Returns `[]` when the property has
    no amenity rows. The default response stays lean; consumers must opt in.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):
        include (GetPropertyInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetPropertyResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
include=include,

    )).parsed
