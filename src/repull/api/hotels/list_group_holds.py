from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_group_holds_response_200 import ListGroupHoldsResponse200
from ...models.list_group_holds_status import ListGroupHoldsStatus
from ...types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime



def _get_kwargs(
    *,
    listing_id: int | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListGroupHoldsStatus | Unset = UNSET,
    limit: int | Unset = 25,
    cursor: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["listingId"] = listing_id

    params["hotelId"] = hotel_id

    json_start_date: str | Unset = UNSET
    if not isinstance(start_date, Unset):
        json_start_date = start_date.isoformat()
    params["startDate"] = json_start_date

    json_end_date: str | Unset = UNSET
    if not isinstance(end_date, Unset):
        json_end_date = end_date.isoformat()
    params["endDate"] = json_end_date

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["limit"] = limit

    params["cursor"] = cursor


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/group-holds",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListGroupHoldsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListGroupHoldsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListGroupHoldsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    listing_id: int | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListGroupHoldsStatus | Unset = UNSET,
    limit: int | Unset = 25,
    cursor: str | Unset = UNSET,

) -> Response[Error | ListGroupHoldsResponse200]:
    """ List group holds

     Inventory held for groups (weddings, tours, events): per listing (room type) and night, how many
    units are held and how many are already booked against the hold. Holds made in the PMS appear too,
    refreshed on every sync. Book against a hold with `POST /v1/reservations` → `groupHoldId`. See the
    Multi-unit bookings, blocks & holds guide. Units on listings that are inactive in Repull are left
    out, and a hold only on inactive listings is not listed.

    Args:
        listing_id (int | Unset):
        hotel_id (str | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (ListGroupHoldsStatus | Unset):
        limit (int | Unset):  Default: 25.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGroupHoldsResponse200]
     """


    kwargs = _get_kwargs(
        listing_id=listing_id,
hotel_id=hotel_id,
start_date=start_date,
end_date=end_date,
status=status,
limit=limit,
cursor=cursor,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    listing_id: int | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListGroupHoldsStatus | Unset = UNSET,
    limit: int | Unset = 25,
    cursor: str | Unset = UNSET,

) -> Error | ListGroupHoldsResponse200 | None:
    """ List group holds

     Inventory held for groups (weddings, tours, events): per listing (room type) and night, how many
    units are held and how many are already booked against the hold. Holds made in the PMS appear too,
    refreshed on every sync. Book against a hold with `POST /v1/reservations` → `groupHoldId`. See the
    Multi-unit bookings, blocks & holds guide. Units on listings that are inactive in Repull are left
    out, and a hold only on inactive listings is not listed.

    Args:
        listing_id (int | Unset):
        hotel_id (str | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (ListGroupHoldsStatus | Unset):
        limit (int | Unset):  Default: 25.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGroupHoldsResponse200
     """


    return sync_detailed(
        client=client,
listing_id=listing_id,
hotel_id=hotel_id,
start_date=start_date,
end_date=end_date,
status=status,
limit=limit,
cursor=cursor,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    listing_id: int | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListGroupHoldsStatus | Unset = UNSET,
    limit: int | Unset = 25,
    cursor: str | Unset = UNSET,

) -> Response[Error | ListGroupHoldsResponse200]:
    """ List group holds

     Inventory held for groups (weddings, tours, events): per listing (room type) and night, how many
    units are held and how many are already booked against the hold. Holds made in the PMS appear too,
    refreshed on every sync. Book against a hold with `POST /v1/reservations` → `groupHoldId`. See the
    Multi-unit bookings, blocks & holds guide. Units on listings that are inactive in Repull are left
    out, and a hold only on inactive listings is not listed.

    Args:
        listing_id (int | Unset):
        hotel_id (str | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (ListGroupHoldsStatus | Unset):
        limit (int | Unset):  Default: 25.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGroupHoldsResponse200]
     """


    kwargs = _get_kwargs(
        listing_id=listing_id,
hotel_id=hotel_id,
start_date=start_date,
end_date=end_date,
status=status,
limit=limit,
cursor=cursor,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    listing_id: int | Unset = UNSET,
    hotel_id: str | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListGroupHoldsStatus | Unset = UNSET,
    limit: int | Unset = 25,
    cursor: str | Unset = UNSET,

) -> Error | ListGroupHoldsResponse200 | None:
    """ List group holds

     Inventory held for groups (weddings, tours, events): per listing (room type) and night, how many
    units are held and how many are already booked against the hold. Holds made in the PMS appear too,
    refreshed on every sync. Book against a hold with `POST /v1/reservations` → `groupHoldId`. See the
    Multi-unit bookings, blocks & holds guide. Units on listings that are inactive in Repull are left
    out, and a hold only on inactive listings is not listed.

    Args:
        listing_id (int | Unset):
        hotel_id (str | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (ListGroupHoldsStatus | Unset):
        limit (int | Unset):  Default: 25.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGroupHoldsResponse200
     """


    return (await asyncio_detailed(
        client=client,
listing_id=listing_id,
hotel_id=hotel_id,
start_date=start_date,
end_date=end_date,
status=status,
limit=limit,
cursor=cursor,

    )).parsed
