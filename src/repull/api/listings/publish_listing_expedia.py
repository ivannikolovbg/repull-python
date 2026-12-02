from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.publish_listing_expedia_body import PublishListingExpediaBody
from ...models.publish_listing_expedia_response_200 import PublishListingExpediaResponse200
from ...models.publish_listing_expedia_response_202 import PublishListingExpediaResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: PublishListingExpediaBody | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/listings/{id}/publish/expedia".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202 | None:
    if response.status_code == 200:
        response_200 = PublishListingExpediaResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = PublishListingExpediaResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202]:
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
    body: PublishListingExpediaBody | Unset = UNSET,

) -> Response[Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202]:
    """ Publish a listing's content to Expedia

     Send the listing's content to Expedia Partner Central (counterpart of `POST
    /v1/listings/{id}/publish/vrbo`).

    With `propertyId` the listing fills that property: a room type is created (or `roomTypeId` updated),
    check-in/out and policies, photos, and the listing is mapped as one of the room type's units.
    Without it a property is created (Partner Central takes properties with 2+ units; send `units`,
    `legalEntity` and `tax`).

    `dryRun: true` returns what would be sent and what is `missing`, sending nothing. Otherwise the
    writes run as Partner Central jobs: `202` with `result.publishId` and `result.jobs`; follow them
    with `GET` and `?publishId=`.

    Args:
        id (int):
        body (PublishListingExpediaBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202]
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
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PublishListingExpediaBody | Unset = UNSET,

) -> Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202 | None:
    """ Publish a listing's content to Expedia

     Send the listing's content to Expedia Partner Central (counterpart of `POST
    /v1/listings/{id}/publish/vrbo`).

    With `propertyId` the listing fills that property: a room type is created (or `roomTypeId` updated),
    check-in/out and policies, photos, and the listing is mapped as one of the room type's units.
    Without it a property is created (Partner Central takes properties with 2+ units; send `units`,
    `legalEntity` and `tax`).

    `dryRun: true` returns what would be sent and what is `missing`, sending nothing. Otherwise the
    writes run as Partner Central jobs: `202` with `result.publishId` and `result.jobs`; follow them
    with `GET` and `?publishId=`.

    Args:
        id (int):
        body (PublishListingExpediaBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PublishListingExpediaBody | Unset = UNSET,

) -> Response[Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202]:
    """ Publish a listing's content to Expedia

     Send the listing's content to Expedia Partner Central (counterpart of `POST
    /v1/listings/{id}/publish/vrbo`).

    With `propertyId` the listing fills that property: a room type is created (or `roomTypeId` updated),
    check-in/out and policies, photos, and the listing is mapped as one of the room type's units.
    Without it a property is created (Partner Central takes properties with 2+ units; send `units`,
    `legalEntity` and `tax`).

    `dryRun: true` returns what would be sent and what is `missing`, sending nothing. Otherwise the
    writes run as Partner Central jobs: `202` with `result.publishId` and `result.jobs`; follow them
    with `GET` and `?publishId=`.

    Args:
        id (int):
        body (PublishListingExpediaBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202]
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
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PublishListingExpediaBody | Unset = UNSET,

) -> Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202 | None:
    """ Publish a listing's content to Expedia

     Send the listing's content to Expedia Partner Central (counterpart of `POST
    /v1/listings/{id}/publish/vrbo`).

    With `propertyId` the listing fills that property: a room type is created (or `roomTypeId` updated),
    check-in/out and policies, photos, and the listing is mapped as one of the room type's units.
    Without it a property is created (Partner Central takes properties with 2+ units; send `units`,
    `legalEntity` and `tax`).

    `dryRun: true` returns what would be sent and what is `missing`, sending nothing. Otherwise the
    writes run as Partner Central jobs: `202` with `result.publishId` and `result.jobs`; follow them
    with `GET` and `?publishId=`.

    Args:
        id (int):
        body (PublishListingExpediaBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PublishListingExpediaResponse200 | PublishListingExpediaResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
