from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.airbnb_optimize_listing_response import AirbnbOptimizeListingResponse
from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}/optimize".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AirbnbOptimizeListingResponse | Any | Error | None:
    if response.status_code == 200:
        response_200 = AirbnbOptimizeListingResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AirbnbOptimizeListingResponse | Any | Error]:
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

) -> Response[AirbnbOptimizeListingResponse | Any | Error]:
    """ Get Optimize for Airbnb for a listing

     Optimize for Airbnb for one listing: whether Airbnb has switched it on for the listing's Airbnb
    account (`feature`), the opportunities Airbnb offers (nights it expects to sell well — a
    `stayPeriod`, offered during a `bookingPeriod`), the latest decision on each, and the listing's
    holds with what each other channel is doing.

    Opt in or out with `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}`. While a hold
    is in force its nights sell on Airbnb only: Repull closes them on every other connected channel and
    reopens the free ones when the booking period ends. Airbnb's demand insight is not a guarantee of
    bookings.

    Opportunities are refreshed when Airbnb announces a change and at least daily;
    `airbnb.optimize.opportunities_refreshed` fires when something new arrives.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbOptimizeListingResponse | Any | Error]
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

) -> AirbnbOptimizeListingResponse | Any | Error | None:
    """ Get Optimize for Airbnb for a listing

     Optimize for Airbnb for one listing: whether Airbnb has switched it on for the listing's Airbnb
    account (`feature`), the opportunities Airbnb offers (nights it expects to sell well — a
    `stayPeriod`, offered during a `bookingPeriod`), the latest decision on each, and the listing's
    holds with what each other channel is doing.

    Opt in or out with `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}`. While a hold
    is in force its nights sell on Airbnb only: Repull closes them on every other connected channel and
    reopens the free ones when the booking period ends. Airbnb's demand insight is not a guarantee of
    bookings.

    Opportunities are refreshed when Airbnb announces a change and at least daily;
    `airbnb.optimize.opportunities_refreshed` fires when something new arrives.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbOptimizeListingResponse | Any | Error
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[AirbnbOptimizeListingResponse | Any | Error]:
    """ Get Optimize for Airbnb for a listing

     Optimize for Airbnb for one listing: whether Airbnb has switched it on for the listing's Airbnb
    account (`feature`), the opportunities Airbnb offers (nights it expects to sell well — a
    `stayPeriod`, offered during a `bookingPeriod`), the latest decision on each, and the listing's
    holds with what each other channel is doing.

    Opt in or out with `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}`. While a hold
    is in force its nights sell on Airbnb only: Repull closes them on every other connected channel and
    reopens the free ones when the booking period ends. Airbnb's demand insight is not a guarantee of
    bookings.

    Opportunities are refreshed when Airbnb announces a change and at least daily;
    `airbnb.optimize.opportunities_refreshed` fires when something new arrives.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbOptimizeListingResponse | Any | Error]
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

) -> AirbnbOptimizeListingResponse | Any | Error | None:
    """ Get Optimize for Airbnb for a listing

     Optimize for Airbnb for one listing: whether Airbnb has switched it on for the listing's Airbnb
    account (`feature`), the opportunities Airbnb offers (nights it expects to sell well — a
    `stayPeriod`, offered during a `bookingPeriod`), the latest decision on each, and the listing's
    holds with what each other channel is doing.

    Opt in or out with `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}`. While a hold
    is in force its nights sell on Airbnb only: Repull closes them on every other connected channel and
    reopens the free ones when the booking period ends. Airbnb's demand insight is not a guarantee of
    bookings.

    Opportunities are refreshed when Airbnb announces a change and at least daily;
    `airbnb.optimize.opportunities_refreshed` fires when something new arrives.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-optimize

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbOptimizeListingResponse | Any | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
