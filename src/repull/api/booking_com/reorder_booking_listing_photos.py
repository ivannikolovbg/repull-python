from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reorder_booking_listing_photos_body import ReorderBookingListingPhotosBody
from ...models.reorder_booking_listing_photos_response_200 import ReorderBookingListingPhotosResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ReorderBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/booking/listings/{id}/photos/order".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ReorderBookingListingPhotosResponse200 | None:
    if response.status_code == 200:
        response_200 = ReorderBookingListingPhotosResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ReorderBookingListingPhotosResponse200]:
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
    body: ReorderBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | ReorderBookingListingPhotosResponse200]:
    r""" Reorder the Booking.com photos

     Put the photos in this order, first photo first. Photos left out keep their order after the ones
    sent (as on Airbnb and Vrbo), so moving one photo to the front is `{\"photo_ids\": [\"<id>\"]}`.
    Booking.com ignores a manual order while its smart ordering is on, so Repull turns smart ordering
    off first and says so in `note`. `room_gallery: true` orders this listing's room gallery instead
    (rooms have no smart ordering). Duplicates, and ids not in that gallery, are refused before anything
    is sent. Re-sending the order already in place sends nothing.

    Booking.com keeps photos per PROPERTY; each room — the unit a Repull listing is mapped to — has its
    own gallery drawn from them. So every photo of the property is listed, and `inRoomGallery` marks the
    ones in this listing's room gallery (Expedia's `onRoomType`). Photo ids are the `id`s of `GET
    …/photos`; a photo that is not on this listing's property is refused with `404` before anything is
    sent.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (ReorderBookingListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReorderBookingListingPhotosResponse200]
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
    body: ReorderBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> Error | ReorderBookingListingPhotosResponse200 | None:
    r""" Reorder the Booking.com photos

     Put the photos in this order, first photo first. Photos left out keep their order after the ones
    sent (as on Airbnb and Vrbo), so moving one photo to the front is `{\"photo_ids\": [\"<id>\"]}`.
    Booking.com ignores a manual order while its smart ordering is on, so Repull turns smart ordering
    off first and says so in `note`. `room_gallery: true` orders this listing's room gallery instead
    (rooms have no smart ordering). Duplicates, and ids not in that gallery, are refused before anything
    is sent. Re-sending the order already in place sends nothing.

    Booking.com keeps photos per PROPERTY; each room — the unit a Repull listing is mapped to — has its
    own gallery drawn from them. So every photo of the property is listed, and `inRoomGallery` marks the
    ones in this listing's room gallery (Expedia's `onRoomType`). Photo ids are the `id`s of `GET
    …/photos`; a photo that is not on this listing's property is refused with `404` before anything is
    sent.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (ReorderBookingListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReorderBookingListingPhotosResponse200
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
    body: ReorderBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> Response[Error | ReorderBookingListingPhotosResponse200]:
    r""" Reorder the Booking.com photos

     Put the photos in this order, first photo first. Photos left out keep their order after the ones
    sent (as on Airbnb and Vrbo), so moving one photo to the front is `{\"photo_ids\": [\"<id>\"]}`.
    Booking.com ignores a manual order while its smart ordering is on, so Repull turns smart ordering
    off first and says so in `note`. `room_gallery: true` orders this listing's room gallery instead
    (rooms have no smart ordering). Duplicates, and ids not in that gallery, are refused before anything
    is sent. Re-sending the order already in place sends nothing.

    Booking.com keeps photos per PROPERTY; each room — the unit a Repull listing is mapped to — has its
    own gallery drawn from them. So every photo of the property is listed, and `inRoomGallery` marks the
    ones in this listing's room gallery (Expedia's `onRoomType`). Photo ids are the `id`s of `GET
    …/photos`; a photo that is not on this listing's property is refused with `404` before anything is
    sent.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (ReorderBookingListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReorderBookingListingPhotosResponse200]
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
    body: ReorderBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> Error | ReorderBookingListingPhotosResponse200 | None:
    r""" Reorder the Booking.com photos

     Put the photos in this order, first photo first. Photos left out keep their order after the ones
    sent (as on Airbnb and Vrbo), so moving one photo to the front is `{\"photo_ids\": [\"<id>\"]}`.
    Booking.com ignores a manual order while its smart ordering is on, so Repull turns smart ordering
    off first and says so in `note`. `room_gallery: true` orders this listing's room gallery instead
    (rooms have no smart ordering). Duplicates, and ids not in that gallery, are refused before anything
    is sent. Re-sending the order already in place sends nothing.

    Booking.com keeps photos per PROPERTY; each room — the unit a Repull listing is mapped to — has its
    own gallery drawn from them. So every photo of the property is listed, and `inRoomGallery` marks the
    ones in this listing's room gallery (Expedia's `onRoomType`). Photo ids are the `id`s of `GET
    …/photos`; a photo that is not on this listing's property is refused with `404` before anything is
    sent.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (ReorderBookingListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReorderBookingListingPhotosResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
