from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_airbnb_property_photos_body import AddAirbnbPropertyPhotosBody
from ...models.add_airbnb_property_photos_response_201 import AddAirbnbPropertyPhotosResponse201
from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: AddAirbnbPropertyPhotosBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/airbnb/properties/{id}/photos".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AddAirbnbPropertyPhotosResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddAirbnbPropertyPhotosResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AddAirbnbPropertyPhotosResponse201 | Error]:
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
    body: AddAirbnbPropertyPhotosBody,

) -> Response[AddAirbnbPropertyPhotosResponse201 | Error]:
    """ Add photos to an Airbnb property

     The photos of the PROPERTY (the building, its shared spaces) — not of a room. Room photos stay on
    each listing (`/v1/channels/airbnb/listings/{id}/photos`), and a room needs its own photos even when
    the property has a full set.

    Add photos by public `https://` url (Airbnb fetches them). Each goes to the end of its `collection`
    (`additional` unless you name `overview`). Up to 20 per request. Returns every photo of the property
    afterwards. Needs Full access.

    Args:
        id (str):
        body (AddAirbnbPropertyPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddAirbnbPropertyPhotosResponse201 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddAirbnbPropertyPhotosBody,

) -> AddAirbnbPropertyPhotosResponse201 | Error | None:
    """ Add photos to an Airbnb property

     The photos of the PROPERTY (the building, its shared spaces) — not of a room. Room photos stay on
    each listing (`/v1/channels/airbnb/listings/{id}/photos`), and a room needs its own photos even when
    the property has a full set.

    Add photos by public `https://` url (Airbnb fetches them). Each goes to the end of its `collection`
    (`additional` unless you name `overview`). Up to 20 per request. Returns every photo of the property
    afterwards. Needs Full access.

    Args:
        id (str):
        body (AddAirbnbPropertyPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddAirbnbPropertyPhotosResponse201 | Error
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddAirbnbPropertyPhotosBody,

) -> Response[AddAirbnbPropertyPhotosResponse201 | Error]:
    """ Add photos to an Airbnb property

     The photos of the PROPERTY (the building, its shared spaces) — not of a room. Room photos stay on
    each listing (`/v1/channels/airbnb/listings/{id}/photos`), and a room needs its own photos even when
    the property has a full set.

    Add photos by public `https://` url (Airbnb fetches them). Each goes to the end of its `collection`
    (`additional` unless you name `overview`). Up to 20 per request. Returns every photo of the property
    afterwards. Needs Full access.

    Args:
        id (str):
        body (AddAirbnbPropertyPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddAirbnbPropertyPhotosResponse201 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddAirbnbPropertyPhotosBody,

) -> AddAirbnbPropertyPhotosResponse201 | Error | None:
    """ Add photos to an Airbnb property

     The photos of the PROPERTY (the building, its shared spaces) — not of a room. Room photos stay on
    each listing (`/v1/channels/airbnb/listings/{id}/photos`), and a room needs its own photos even when
    the property has a full set.

    Add photos by public `https://` url (Airbnb fetches them). Each goes to the end of its `collection`
    (`additional` unless you name `overview`). Up to 20 per request. Returns every photo of the property
    afterwards. Needs Full access.

    Args:
        id (str):
        body (AddAirbnbPropertyPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddAirbnbPropertyPhotosResponse201 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
