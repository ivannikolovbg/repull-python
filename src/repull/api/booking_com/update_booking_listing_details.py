from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_booking_listing_details_body import UpdateBookingListingDetailsBody
from ...models.update_booking_listing_details_response_200 import UpdateBookingListingDetailsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateBookingListingDetailsBody,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/booking/listings/{id}/details".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateBookingListingDetailsResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateBookingListingDetailsResponse200.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateBookingListingDetailsResponse200]:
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
    body: UpdateBookingListingDetailsBody,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | UpdateBookingListingDetailsResponse200]:
    """ Set the Booking.com room size and floors

     Set the room's size (`interiorSize: { value, unit: sqm | sqft }`, as on Vrbo) and the floors it is
    on (`floors`, 0 = ground floor). Only what differs from Booking.com is sent, one part at a time, so
    a refused part does not stop the other: some refused is `200` with `errors`, all refused is `422
    booking_rejected`. The answer is read back from Booking.com.

    What lands is also stored on the listing, so a later `POST /v1/listings/{id}/publish/booking` sends
    the same instead of reverting it (`storedOnListingId`). The size goes to `details.propertySize`, the
    lowest floor to `details.listingFloor`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UpdateBookingListingDetailsBody): At least one of `interiorSize`, `floors`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateBookingListingDetailsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
hotel_id=hotel_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBookingListingDetailsBody,
    hotel_id: str | Unset = UNSET,

) -> Error | UpdateBookingListingDetailsResponse200 | None:
    """ Set the Booking.com room size and floors

     Set the room's size (`interiorSize: { value, unit: sqm | sqft }`, as on Vrbo) and the floors it is
    on (`floors`, 0 = ground floor). Only what differs from Booking.com is sent, one part at a time, so
    a refused part does not stop the other: some refused is `200` with `errors`, all refused is `422
    booking_rejected`. The answer is read back from Booking.com.

    What lands is also stored on the listing, so a later `POST /v1/listings/{id}/publish/booking` sends
    the same instead of reverting it (`storedOnListingId`). The size goes to `details.propertySize`, the
    lowest floor to `details.listingFloor`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UpdateBookingListingDetailsBody): At least one of `interiorSize`, `floors`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateBookingListingDetailsResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBookingListingDetailsBody,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | UpdateBookingListingDetailsResponse200]:
    """ Set the Booking.com room size and floors

     Set the room's size (`interiorSize: { value, unit: sqm | sqft }`, as on Vrbo) and the floors it is
    on (`floors`, 0 = ground floor). Only what differs from Booking.com is sent, one part at a time, so
    a refused part does not stop the other: some refused is `200` with `errors`, all refused is `422
    booking_rejected`. The answer is read back from Booking.com.

    What lands is also stored on the listing, so a later `POST /v1/listings/{id}/publish/booking` sends
    the same instead of reverting it (`storedOnListingId`). The size goes to `details.propertySize`, the
    lowest floor to `details.listingFloor`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UpdateBookingListingDetailsBody): At least one of `interiorSize`, `floors`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateBookingListingDetailsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
hotel_id=hotel_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBookingListingDetailsBody,
    hotel_id: str | Unset = UNSET,

) -> Error | UpdateBookingListingDetailsResponse200 | None:
    """ Set the Booking.com room size and floors

     Set the room's size (`interiorSize: { value, unit: sqm | sqft }`, as on Vrbo) and the floors it is
    on (`floors`, 0 = ground floor). Only what differs from Booking.com is sent, one part at a time, so
    a refused part does not stop the other: some refused is `200` with `errors`, all refused is `422
    booking_rejected`. The answer is read back from Booking.com.

    What lands is also stored on the listing, so a later `POST /v1/listings/{id}/publish/booking` sends
    the same instead of reverting it (`storedOnListingId`). The size goes to `details.propertySize`, the
    lowest floor to `details.listingFloor`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UpdateBookingListingDetailsBody): At least one of `interiorSize`, `floors`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateBookingListingDetailsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
