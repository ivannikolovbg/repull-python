from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_airbnb_property_photo_response_200 import DeleteAirbnbPropertyPhotoResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    photo_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["photo_id"] = photo_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/channels/airbnb/properties/{id}/photos".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DeleteAirbnbPropertyPhotoResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteAirbnbPropertyPhotoResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DeleteAirbnbPropertyPhotoResponse200 | Error]:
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
    photo_id: str | Unset = UNSET,

) -> Response[DeleteAirbnbPropertyPhotoResponse200 | Error]:
    r""" Delete an Airbnb property photo

     The photos of the PROPERTY (the building, its shared spaces) — not of a room. Room photos stay on
    each listing (`/v1/channels/airbnb/listings/{id}/photos`), and a room needs its own photos even when
    the property has a full set.

    Remove one photo (`?photo_id=`, or `{\"photo_id\": \"…\"}` in the body). Returns every photo left.
    Needs Full access.

    Args:
        id (str):
        photo_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteAirbnbPropertyPhotoResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
photo_id=photo_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    photo_id: str | Unset = UNSET,

) -> DeleteAirbnbPropertyPhotoResponse200 | Error | None:
    r""" Delete an Airbnb property photo

     The photos of the PROPERTY (the building, its shared spaces) — not of a room. Room photos stay on
    each listing (`/v1/channels/airbnb/listings/{id}/photos`), and a room needs its own photos even when
    the property has a full set.

    Remove one photo (`?photo_id=`, or `{\"photo_id\": \"…\"}` in the body). Returns every photo left.
    Needs Full access.

    Args:
        id (str):
        photo_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteAirbnbPropertyPhotoResponse200 | Error
     """


    return sync_detailed(
        id=id,
client=client,
photo_id=photo_id,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    photo_id: str | Unset = UNSET,

) -> Response[DeleteAirbnbPropertyPhotoResponse200 | Error]:
    r""" Delete an Airbnb property photo

     The photos of the PROPERTY (the building, its shared spaces) — not of a room. Room photos stay on
    each listing (`/v1/channels/airbnb/listings/{id}/photos`), and a room needs its own photos even when
    the property has a full set.

    Remove one photo (`?photo_id=`, or `{\"photo_id\": \"…\"}` in the body). Returns every photo left.
    Needs Full access.

    Args:
        id (str):
        photo_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteAirbnbPropertyPhotoResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
photo_id=photo_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    photo_id: str | Unset = UNSET,

) -> DeleteAirbnbPropertyPhotoResponse200 | Error | None:
    r""" Delete an Airbnb property photo

     The photos of the PROPERTY (the building, its shared spaces) — not of a room. Room photos stay on
    each listing (`/v1/channels/airbnb/listings/{id}/photos`), and a room needs its own photos even when
    the property has a full set.

    Remove one photo (`?photo_id=`, or `{\"photo_id\": \"…\"}` in the body). Returns every photo left.
    Needs Full access.

    Args:
        id (str):
        photo_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteAirbnbPropertyPhotoResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
photo_id=photo_id,

    )).parsed
