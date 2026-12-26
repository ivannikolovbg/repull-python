from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_reservation_virtual_card_response_200 import GetReservationVirtualCardResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    x_account_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_account_id, Unset):
        headers["X-Account-Id"] = x_account_id



    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/reservations/{id}/virtual-card".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetReservationVirtualCardResponse200 | None:
    if response.status_code == 200:
        response_200 = GetReservationVirtualCardResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetReservationVirtualCardResponse200]:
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
    x_account_id: str | Unset = UNSET,

) -> Response[Error | GetReservationVirtualCardResponse200]:
    """ Get a reservation's virtual card

     The one-off virtual card a channel issued to pay for this booking — full number, expiry, security
    code, holder, the day it can be charged from and the amount — so you can charge it. For bookings the
    channel collects and pays by virtual card, such as **Expedia Collect**; also Booking.com bookings
    whose card is stored.

    `paymentCollection.virtualCard.detailsAvailable` on `GET /v1/reservations/{id}` says beforehand
    whether a card is here, and `detailsUrl` is this path. The card is read-only and is never sent in
    webhooks or kept in your request logs.

    Card details are delivered only to workspaces with **Card access** on (dashboard → Settings →
    Security; every member needs two-factor authentication): `403 card_access_disabled` otherwise.
    Returns **404** `not_found` when the reservation is not in this workspace, and **404**
    `virtual_card_not_found` when it has no card with its full details stored. `403 listing_inactive`
    when the reservation is on an inactive listing.

    Args:
        id (int):
        x_account_id (str | Unset):  Example: 126.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetReservationVirtualCardResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
x_account_id=x_account_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_account_id: str | Unset = UNSET,

) -> Error | GetReservationVirtualCardResponse200 | None:
    """ Get a reservation's virtual card

     The one-off virtual card a channel issued to pay for this booking — full number, expiry, security
    code, holder, the day it can be charged from and the amount — so you can charge it. For bookings the
    channel collects and pays by virtual card, such as **Expedia Collect**; also Booking.com bookings
    whose card is stored.

    `paymentCollection.virtualCard.detailsAvailable` on `GET /v1/reservations/{id}` says beforehand
    whether a card is here, and `detailsUrl` is this path. The card is read-only and is never sent in
    webhooks or kept in your request logs.

    Card details are delivered only to workspaces with **Card access** on (dashboard → Settings →
    Security; every member needs two-factor authentication): `403 card_access_disabled` otherwise.
    Returns **404** `not_found` when the reservation is not in this workspace, and **404**
    `virtual_card_not_found` when it has no card with its full details stored. `403 listing_inactive`
    when the reservation is on an inactive listing.

    Args:
        id (int):
        x_account_id (str | Unset):  Example: 126.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetReservationVirtualCardResponse200
     """


    return sync_detailed(
        id=id,
client=client,
x_account_id=x_account_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_account_id: str | Unset = UNSET,

) -> Response[Error | GetReservationVirtualCardResponse200]:
    """ Get a reservation's virtual card

     The one-off virtual card a channel issued to pay for this booking — full number, expiry, security
    code, holder, the day it can be charged from and the amount — so you can charge it. For bookings the
    channel collects and pays by virtual card, such as **Expedia Collect**; also Booking.com bookings
    whose card is stored.

    `paymentCollection.virtualCard.detailsAvailable` on `GET /v1/reservations/{id}` says beforehand
    whether a card is here, and `detailsUrl` is this path. The card is read-only and is never sent in
    webhooks or kept in your request logs.

    Card details are delivered only to workspaces with **Card access** on (dashboard → Settings →
    Security; every member needs two-factor authentication): `403 card_access_disabled` otherwise.
    Returns **404** `not_found` when the reservation is not in this workspace, and **404**
    `virtual_card_not_found` when it has no card with its full details stored. `403 listing_inactive`
    when the reservation is on an inactive listing.

    Args:
        id (int):
        x_account_id (str | Unset):  Example: 126.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetReservationVirtualCardResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
x_account_id=x_account_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_account_id: str | Unset = UNSET,

) -> Error | GetReservationVirtualCardResponse200 | None:
    """ Get a reservation's virtual card

     The one-off virtual card a channel issued to pay for this booking — full number, expiry, security
    code, holder, the day it can be charged from and the amount — so you can charge it. For bookings the
    channel collects and pays by virtual card, such as **Expedia Collect**; also Booking.com bookings
    whose card is stored.

    `paymentCollection.virtualCard.detailsAvailable` on `GET /v1/reservations/{id}` says beforehand
    whether a card is here, and `detailsUrl` is this path. The card is read-only and is never sent in
    webhooks or kept in your request logs.

    Card details are delivered only to workspaces with **Card access** on (dashboard → Settings →
    Security; every member needs two-factor authentication): `403 card_access_disabled` otherwise.
    Returns **404** `not_found` when the reservation is not in this workspace, and **404**
    `virtual_card_not_found` when it has no card with its full details stored. `403 listing_inactive`
    when the reservation is on an inactive listing.

    Args:
        id (int):
        x_account_id (str | Unset):  Example: 126.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetReservationVirtualCardResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
x_account_id=x_account_id,

    )).parsed
