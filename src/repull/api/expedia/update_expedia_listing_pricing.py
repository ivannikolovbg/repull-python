from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_expedia_listing_pricing_body import UpdateExpediaListingPricingBody
from ...models.update_expedia_listing_pricing_response_200 import UpdateExpediaListingPricingResponse200
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateExpediaListingPricingBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/expedia/listings/{id}/pricing".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateExpediaListingPricingResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateExpediaListingPricingResponse200.from_dict(response.json())



        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateExpediaListingPricingResponse200]:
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
    body: UpdateExpediaListingPricingBody,

) -> Response[Error | UpdateExpediaListingPricingResponse200]:
    r""" Set the listing's Expedia prices

     **Deprecated** — use `PUT /v1/availability/{id}`, which does the same for every channel. This
    endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the [migration
    guide](https://repull.dev/docs/channel-endpoints-migration#expedia-availability). It is removed only
    once no one calls it.

    An alias of `PUT /v1/availability/{propertyId}` (the same write and answer, plus `expedia`), which
    also takes `operations[]` with different values per night. `channels` can only be `[\"expedia\"]`
    here (any other is `422 invalid_params` on `channels`); without it the write goes to every channel
    the listing is on. Writes the listing's calendar for `dates` and marks its Expedia room type's
    nights for the next rates & availability push, which recomputes the room type from all its units.
    The calendar is the listing's own: every channel the listing is on gets the change. The `expedia`
    entry in `synced.channels` is `queued`. Open or close nights with `PUT
    /v1/channels/expedia/listings/{id}/availability`.

    Args:
        id (int):
        body (UpdateExpediaListingPricingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateExpediaListingPricingResponse200]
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
    body: UpdateExpediaListingPricingBody,

) -> Error | UpdateExpediaListingPricingResponse200 | None:
    r""" Set the listing's Expedia prices

     **Deprecated** — use `PUT /v1/availability/{id}`, which does the same for every channel. This
    endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the [migration
    guide](https://repull.dev/docs/channel-endpoints-migration#expedia-availability). It is removed only
    once no one calls it.

    An alias of `PUT /v1/availability/{propertyId}` (the same write and answer, plus `expedia`), which
    also takes `operations[]` with different values per night. `channels` can only be `[\"expedia\"]`
    here (any other is `422 invalid_params` on `channels`); without it the write goes to every channel
    the listing is on. Writes the listing's calendar for `dates` and marks its Expedia room type's
    nights for the next rates & availability push, which recomputes the room type from all its units.
    The calendar is the listing's own: every channel the listing is on gets the change. The `expedia`
    entry in `synced.channels` is `queued`. Open or close nights with `PUT
    /v1/channels/expedia/listings/{id}/availability`.

    Args:
        id (int):
        body (UpdateExpediaListingPricingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateExpediaListingPricingResponse200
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
    body: UpdateExpediaListingPricingBody,

) -> Response[Error | UpdateExpediaListingPricingResponse200]:
    r""" Set the listing's Expedia prices

     **Deprecated** — use `PUT /v1/availability/{id}`, which does the same for every channel. This
    endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the [migration
    guide](https://repull.dev/docs/channel-endpoints-migration#expedia-availability). It is removed only
    once no one calls it.

    An alias of `PUT /v1/availability/{propertyId}` (the same write and answer, plus `expedia`), which
    also takes `operations[]` with different values per night. `channels` can only be `[\"expedia\"]`
    here (any other is `422 invalid_params` on `channels`); without it the write goes to every channel
    the listing is on. Writes the listing's calendar for `dates` and marks its Expedia room type's
    nights for the next rates & availability push, which recomputes the room type from all its units.
    The calendar is the listing's own: every channel the listing is on gets the change. The `expedia`
    entry in `synced.channels` is `queued`. Open or close nights with `PUT
    /v1/channels/expedia/listings/{id}/availability`.

    Args:
        id (int):
        body (UpdateExpediaListingPricingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateExpediaListingPricingResponse200]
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
    body: UpdateExpediaListingPricingBody,

) -> Error | UpdateExpediaListingPricingResponse200 | None:
    r""" Set the listing's Expedia prices

     **Deprecated** — use `PUT /v1/availability/{id}`, which does the same for every channel. This
    endpoint keeps working; every response carries `Deprecation: true` and a `Link` to the [migration
    guide](https://repull.dev/docs/channel-endpoints-migration#expedia-availability). It is removed only
    once no one calls it.

    An alias of `PUT /v1/availability/{propertyId}` (the same write and answer, plus `expedia`), which
    also takes `operations[]` with different values per night. `channels` can only be `[\"expedia\"]`
    here (any other is `422 invalid_params` on `channels`); without it the write goes to every channel
    the listing is on. Writes the listing's calendar for `dates` and marks its Expedia room type's
    nights for the next rates & availability push, which recomputes the room type from all its units.
    The calendar is the listing's own: every channel the listing is on gets the change. The `expedia`
    entry in `synced.channels` is `queued`. Open or close nights with `PUT
    /v1/channels/expedia/listings/{id}/availability`.

    Args:
        id (int):
        body (UpdateExpediaListingPricingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateExpediaListingPricingResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
