from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_length_of_stay_discounts_response_200 import GetLengthOfStayDiscountsResponse200
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/pricing/length-of-stay".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetLengthOfStayDiscountsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetLengthOfStayDiscountsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetLengthOfStayDiscountsResponse200]:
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

) -> Response[Error | GetLengthOfStayDiscountsResponse200]:
    """ Get length-of-stay discounts

     The listing's length-of-stay discount tiers (for example 5% off 3+ nights, 10% off 7+, 20% off 28+),
    and for each channel whether the listing is connected and which tiers it takes.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLengthOfStayDiscountsResponse200]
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

) -> Error | GetLengthOfStayDiscountsResponse200 | None:
    """ Get length-of-stay discounts

     The listing's length-of-stay discount tiers (for example 5% off 3+ nights, 10% off 7+, 20% off 28+),
    and for each channel whether the listing is connected and which tiers it takes.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLengthOfStayDiscountsResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetLengthOfStayDiscountsResponse200]:
    """ Get length-of-stay discounts

     The listing's length-of-stay discount tiers (for example 5% off 3+ nights, 10% off 7+, 20% off 28+),
    and for each channel whether the listing is connected and which tiers it takes.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLengthOfStayDiscountsResponse200]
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

) -> Error | GetLengthOfStayDiscountsResponse200 | None:
    """ Get length-of-stay discounts

     The listing's length-of-stay discount tiers (for example 5% off 3+ nights, 10% off 7+, 20% off 28+),
    and for each channel whether the listing is connected and which tiers it takes.

    Returns `403 listing_inactive` when the listing is inactive.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLengthOfStayDiscountsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
