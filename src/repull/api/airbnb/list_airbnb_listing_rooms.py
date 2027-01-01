from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_airbnb_listing_rooms_response_200 import ListAirbnbListingRoomsResponse200
from typing import cast



def _get_kwargs(
    id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}/rooms".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListAirbnbListingRoomsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListAirbnbListingRoomsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListAirbnbListingRoomsResponse200]:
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

) -> Response[Error | ListAirbnbListingRoomsResponse200]:
    """ List Airbnb rooms

     List the rooms configured on an Airbnb listing, in Airbnb's order and numbered within each room type
    (`roomNumber`), each with its sleeping arrangement in `beds`, its accessibility features in
    `roomAccessibilityFeatures` (as Airbnb returns them) and the fixtures written through Repull in
    `roomAmenities` (Airbnb does not return fixtures on its rooms read). Only the rooms of the Airbnb
    listing the connection is live on are returned. Bathrooms come as `full_bathroom` or
    `half_bathroom`, the outside of the home as `exterior`. **Pure DB read** of Repull's copy. Returns
    `404` when the listing has no Airbnb connection in this workspace.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAirbnbListingRoomsResponse200]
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

) -> Error | ListAirbnbListingRoomsResponse200 | None:
    """ List Airbnb rooms

     List the rooms configured on an Airbnb listing, in Airbnb's order and numbered within each room type
    (`roomNumber`), each with its sleeping arrangement in `beds`, its accessibility features in
    `roomAccessibilityFeatures` (as Airbnb returns them) and the fixtures written through Repull in
    `roomAmenities` (Airbnb does not return fixtures on its rooms read). Only the rooms of the Airbnb
    listing the connection is live on are returned. Bathrooms come as `full_bathroom` or
    `half_bathroom`, the outside of the home as `exterior`. **Pure DB read** of Repull's copy. Returns
    `404` when the listing has no Airbnb connection in this workspace.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAirbnbListingRoomsResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ListAirbnbListingRoomsResponse200]:
    """ List Airbnb rooms

     List the rooms configured on an Airbnb listing, in Airbnb's order and numbered within each room type
    (`roomNumber`), each with its sleeping arrangement in `beds`, its accessibility features in
    `roomAccessibilityFeatures` (as Airbnb returns them) and the fixtures written through Repull in
    `roomAmenities` (Airbnb does not return fixtures on its rooms read). Only the rooms of the Airbnb
    listing the connection is live on are returned. Bathrooms come as `full_bathroom` or
    `half_bathroom`, the outside of the home as `exterior`. **Pure DB read** of Repull's copy. Returns
    `404` when the listing has no Airbnb connection in this workspace.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAirbnbListingRoomsResponse200]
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

) -> Error | ListAirbnbListingRoomsResponse200 | None:
    """ List Airbnb rooms

     List the rooms configured on an Airbnb listing, in Airbnb's order and numbered within each room type
    (`roomNumber`), each with its sleeping arrangement in `beds`, its accessibility features in
    `roomAccessibilityFeatures` (as Airbnb returns them) and the fixtures written through Repull in
    `roomAmenities` (Airbnb does not return fixtures on its rooms read). Only the rooms of the Airbnb
    listing the connection is live on are returned. Bathrooms come as `full_bathroom` or
    `half_bathroom`, the outside of the home as `exterior`. **Pure DB read** of Repull's copy. Returns
    `404` when the listing has no Airbnb connection in this workspace.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAirbnbListingRoomsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
