from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_expedia_listing_photos_body import AddExpediaListingPhotosBody
from ...models.add_expedia_listing_photos_response_201 import AddExpediaListingPhotosResponse201
from ...models.add_expedia_listing_photos_response_202 import AddExpediaListingPhotosResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: AddExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/expedia/listings/{id}/photos".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error | None:
    if response.status_code == 201:
        response_201 = AddExpediaListingPhotosResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 202:
        response_202 = AddExpediaListingPhotosResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error]:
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
    body: AddExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> Response[AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error]:
    """ Add photos

     Uploads photos from https URLs. By default they are put on this listing's room type; `room_type:
    false` adds them to the property only. Expedia writes captions itself on processing — set one
    afterwards with PATCH. The answer lists each photo Partner Central created under `added` with its
    `id` — the `photo_id` PATCH, DELETE, `…/photos/order` and `…/photos/cover` take — and the photos it
    did not take under `failed`. A `202` (Partner Central still working) carries the job: its result at
    `GET /v1/channels/expedia/jobs/{jobId}` has the same `added` and `failed`.

    Args:
        id (int):
        wait (bool | Unset):
        body (AddExpediaListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error]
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
    body: AddExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error | None:
    """ Add photos

     Uploads photos from https URLs. By default they are put on this listing's room type; `room_type:
    false` adds them to the property only. Expedia writes captions itself on processing — set one
    afterwards with PATCH. The answer lists each photo Partner Central created under `added` with its
    `id` — the `photo_id` PATCH, DELETE, `…/photos/order` and `…/photos/cover` take — and the photos it
    did not take under `failed`. A `202` (Partner Central still working) carries the job: its result at
    `GET /v1/channels/expedia/jobs/{jobId}` has the same `added` and `failed`.

    Args:
        id (int):
        wait (bool | Unset):
        body (AddExpediaListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error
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
    body: AddExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> Response[AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error]:
    """ Add photos

     Uploads photos from https URLs. By default they are put on this listing's room type; `room_type:
    false` adds them to the property only. Expedia writes captions itself on processing — set one
    afterwards with PATCH. The answer lists each photo Partner Central created under `added` with its
    `id` — the `photo_id` PATCH, DELETE, `…/photos/order` and `…/photos/cover` take — and the photos it
    did not take under `failed`. A `202` (Partner Central still working) carries the job: its result at
    `GET /v1/channels/expedia/jobs/{jobId}` has the same `added` and `failed`.

    Args:
        id (int):
        wait (bool | Unset):
        body (AddExpediaListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error]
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
    body: AddExpediaListingPhotosBody,
    wait: bool | Unset = UNSET,

) -> AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error | None:
    """ Add photos

     Uploads photos from https URLs. By default they are put on this listing's room type; `room_type:
    false` adds them to the property only. Expedia writes captions itself on processing — set one
    afterwards with PATCH. The answer lists each photo Partner Central created under `added` with its
    `id` — the `photo_id` PATCH, DELETE, `…/photos/order` and `…/photos/cover` take — and the photos it
    did not take under `failed`. A `202` (Partner Central still working) carries the job: its result at
    `GET /v1/channels/expedia/jobs/{jobId}` has the same `added` and `failed`.

    Args:
        id (int):
        wait (bool | Unset):
        body (AddExpediaListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddExpediaListingPhotosResponse201 | AddExpediaListingPhotosResponse202 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
wait=wait,

    )).parsed
