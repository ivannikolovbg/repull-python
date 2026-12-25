from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_airbnb_listing_response_200 import GetAirbnbListingResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    include: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["include"] = include


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetAirbnbListingResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAirbnbListingResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetAirbnbListingResponse200]:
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
    include: str | Unset = UNSET,

) -> Response[Error | GetAirbnbListingResponse200]:
    """ Get Airbnb listing

     Fetch all Airbnb connection rows for a single Repull listing id. A property may be linked from
    multiple Airbnb hosts — every match is returned. Pass `?include=amenities` to enrich each row with
    its current Airbnb amenities.

    Each row carries `syncCategory` — Airbnb's own per-listing API sync decision (`sync_all`,
    `sync_rates_and_availability`, or `none`) — and `writable`, which is `false` exactly when that
    category is `none`, meaning Airbnb refuses every write to the listing and Repull returns `403
    listing_not_api_connected` without sending anything. `GET /v1/channels/airbnb/listings` reports both
    fields for the whole portfolio in one call.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):
        include (str | Unset):  Example: amenities.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbListingResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
include=include,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    include: str | Unset = UNSET,

) -> Error | GetAirbnbListingResponse200 | None:
    """ Get Airbnb listing

     Fetch all Airbnb connection rows for a single Repull listing id. A property may be linked from
    multiple Airbnb hosts — every match is returned. Pass `?include=amenities` to enrich each row with
    its current Airbnb amenities.

    Each row carries `syncCategory` — Airbnb's own per-listing API sync decision (`sync_all`,
    `sync_rates_and_availability`, or `none`) — and `writable`, which is `false` exactly when that
    category is `none`, meaning Airbnb refuses every write to the listing and Repull returns `403
    listing_not_api_connected` without sending anything. `GET /v1/channels/airbnb/listings` reports both
    fields for the whole portfolio in one call.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):
        include (str | Unset):  Example: amenities.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbListingResponse200
     """


    return sync_detailed(
        id=id,
client=client,
include=include,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    include: str | Unset = UNSET,

) -> Response[Error | GetAirbnbListingResponse200]:
    """ Get Airbnb listing

     Fetch all Airbnb connection rows for a single Repull listing id. A property may be linked from
    multiple Airbnb hosts — every match is returned. Pass `?include=amenities` to enrich each row with
    its current Airbnb amenities.

    Each row carries `syncCategory` — Airbnb's own per-listing API sync decision (`sync_all`,
    `sync_rates_and_availability`, or `none`) — and `writable`, which is `false` exactly when that
    category is `none`, meaning Airbnb refuses every write to the listing and Repull returns `403
    listing_not_api_connected` without sending anything. `GET /v1/channels/airbnb/listings` reports both
    fields for the whole portfolio in one call.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):
        include (str | Unset):  Example: amenities.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbListingResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
include=include,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    include: str | Unset = UNSET,

) -> Error | GetAirbnbListingResponse200 | None:
    """ Get Airbnb listing

     Fetch all Airbnb connection rows for a single Repull listing id. A property may be linked from
    multiple Airbnb hosts — every match is returned. Pass `?include=amenities` to enrich each row with
    its current Airbnb amenities.

    Each row carries `syncCategory` — Airbnb's own per-listing API sync decision (`sync_all`,
    `sync_rates_and_availability`, or `none`) — and `writable`, which is `false` exactly when that
    category is `none`, meaning Airbnb refuses every write to the listing and Repull returns `403
    listing_not_api_connected` without sending anything. `GET /v1/channels/airbnb/listings` reports both
    fields for the whole portfolio in one call.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):
        include (str | Unset):  Example: amenities.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbListingResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
include=include,

    )).parsed
