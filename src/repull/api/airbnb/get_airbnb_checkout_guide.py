from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_airbnb_checkout_guide_response_200 import GetAirbnbCheckoutGuideResponse200
from typing import cast



def _get_kwargs(
    id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}/checkout-guide".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetAirbnbCheckoutGuideResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAirbnbCheckoutGuideResponse200.from_dict(response.json())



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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetAirbnbCheckoutGuideResponse200]:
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

) -> Response[Error | GetAirbnbCheckoutGuideResponse200]:
    """ Get Airbnb checkout guide

     Return the checkout tasks an Airbnb listing shows guests at departure, in the order Airbnb shows
    them, with the host's note for each (`instructions`, `null` when the task has none). Read from
    Repull's synced copy of the listing; no call to Airbnb. `taskType` uses the same values as
    `checkoutTasks[].taskType` on `PUT /v1/listings/{id}/content`. `data` is empty when the listing has
    no checkout tasks. Returns `404` when the listing has no Airbnb connection in this workspace.

    `contentReview` is Airbnb's review of the checkout additional requests: what it flagged and how to
    fix it (`null` until Airbnb reviews them; full detail at `GET …/content-reviews`).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing keeps syncing, but
    cannot be read or changed through the API until it is activated.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbCheckoutGuideResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetAirbnbCheckoutGuideResponse200 | None:
    """ Get Airbnb checkout guide

     Return the checkout tasks an Airbnb listing shows guests at departure, in the order Airbnb shows
    them, with the host's note for each (`instructions`, `null` when the task has none). Read from
    Repull's synced copy of the listing; no call to Airbnb. `taskType` uses the same values as
    `checkoutTasks[].taskType` on `PUT /v1/listings/{id}/content`. `data` is empty when the listing has
    no checkout tasks. Returns `404` when the listing has no Airbnb connection in this workspace.

    `contentReview` is Airbnb's review of the checkout additional requests: what it flagged and how to
    fix it (`null` until Airbnb reviews them; full detail at `GET …/content-reviews`).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing keeps syncing, but
    cannot be read or changed through the API until it is activated.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbCheckoutGuideResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetAirbnbCheckoutGuideResponse200]:
    """ Get Airbnb checkout guide

     Return the checkout tasks an Airbnb listing shows guests at departure, in the order Airbnb shows
    them, with the host's note for each (`instructions`, `null` when the task has none). Read from
    Repull's synced copy of the listing; no call to Airbnb. `taskType` uses the same values as
    `checkoutTasks[].taskType` on `PUT /v1/listings/{id}/content`. `data` is empty when the listing has
    no checkout tasks. Returns `404` when the listing has no Airbnb connection in this workspace.

    `contentReview` is Airbnb's review of the checkout additional requests: what it flagged and how to
    fix it (`null` until Airbnb reviews them; full detail at `GET …/content-reviews`).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing keeps syncing, but
    cannot be read or changed through the API until it is activated.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbCheckoutGuideResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetAirbnbCheckoutGuideResponse200 | None:
    """ Get Airbnb checkout guide

     Return the checkout tasks an Airbnb listing shows guests at departure, in the order Airbnb shows
    them, with the host's note for each (`instructions`, `null` when the task has none). Read from
    Repull's synced copy of the listing; no call to Airbnb. `taskType` uses the same values as
    `checkoutTasks[].taskType` on `PUT /v1/listings/{id}/content`. `data` is empty when the listing has
    no checkout tasks. Returns `404` when the listing has no Airbnb connection in this workspace.

    `contentReview` is Airbnb's review of the checkout additional requests: what it flagged and how to
    fix it (`null` until Airbnb reviews them; full detail at `GET …/content-reviews`).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing keeps syncing, but
    cannot be read or changed through the API until it is activated.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbCheckoutGuideResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
