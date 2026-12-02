from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_expedia_listing_photos_body import DeleteExpediaListingPhotosBody
from ...models.delete_expedia_listing_photos_response_200 import DeleteExpediaListingPhotosResponse200
from ...models.delete_expedia_listing_photos_response_202 import DeleteExpediaListingPhotosResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: DeleteExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/channels/expedia/listings/{id}/photos".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteExpediaListingPhotosResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = DeleteExpediaListingPhotosResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error]:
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
    body: DeleteExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> Response[DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error]:
    """ Delete photos

     Removes photos from the gallery (Partner Central keeps them restorable).

    Args:
        id (int):
        wait (bool | Unset):
        body (DeleteExpediaListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error]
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
    body: DeleteExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error | None:
    """ Delete photos

     Removes photos from the gallery (Partner Central keeps them restorable).

    Args:
        id (int):
        wait (bool | Unset):
        body (DeleteExpediaListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error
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
    body: DeleteExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> Response[DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error]:
    """ Delete photos

     Removes photos from the gallery (Partner Central keeps them restorable).

    Args:
        id (int):
        wait (bool | Unset):
        body (DeleteExpediaListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error]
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
    body: DeleteExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error | None:
    """ Delete photos

     Removes photos from the gallery (Partner Central keeps them restorable).

    Args:
        id (int):
        wait (bool | Unset):
        body (DeleteExpediaListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteExpediaListingPhotosResponse200 | DeleteExpediaListingPhotosResponse202 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
wait=wait,

    )).parsed
