from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_booking_listing_photos_body import AddBookingListingPhotosBody
from ...models.add_booking_listing_photos_response_201 import AddBookingListingPhotosResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: AddBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/booking/listings/{id}/photos".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AddBookingListingPhotosResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddBookingListingPhotosResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AddBookingListingPhotosResponse201 | Error]:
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
    body: AddBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> Response[AddBookingListingPhotosResponse201 | Error]:
    """ Add photos to Booking.com

     Add 1–20 photos from hosted http(s) image URLs (JPEG or PNG) Booking.com downloads, each with
    optional `tag_ids`. Booking.com processes them in the background (seconds to minutes); they then
    appear in `GET …/photos`. Put one in this listing's room gallery with `PATCH …/photos` `{ photo_id,
    room_gallery: true }`, make it the main photo with `PUT …/photos/cover`, move it with `PUT
    …/photos/order`.

    Booking.com photos have no caption and Booking.com takes no image data: `caption` and `image` are
    refused with `422` naming the field.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (AddBookingListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddBookingListingPhotosResponse201 | Error]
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
    body: AddBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> AddBookingListingPhotosResponse201 | Error | None:
    """ Add photos to Booking.com

     Add 1–20 photos from hosted http(s) image URLs (JPEG or PNG) Booking.com downloads, each with
    optional `tag_ids`. Booking.com processes them in the background (seconds to minutes); they then
    appear in `GET …/photos`. Put one in this listing's room gallery with `PATCH …/photos` `{ photo_id,
    room_gallery: true }`, make it the main photo with `PUT …/photos/cover`, move it with `PUT
    …/photos/order`.

    Booking.com photos have no caption and Booking.com takes no image data: `caption` and `image` are
    refused with `422` naming the field.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (AddBookingListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddBookingListingPhotosResponse201 | Error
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
    body: AddBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> Response[AddBookingListingPhotosResponse201 | Error]:
    """ Add photos to Booking.com

     Add 1–20 photos from hosted http(s) image URLs (JPEG or PNG) Booking.com downloads, each with
    optional `tag_ids`. Booking.com processes them in the background (seconds to minutes); they then
    appear in `GET …/photos`. Put one in this listing's room gallery with `PATCH …/photos` `{ photo_id,
    room_gallery: true }`, make it the main photo with `PUT …/photos/cover`, move it with `PUT
    …/photos/order`.

    Booking.com photos have no caption and Booking.com takes no image data: `caption` and `image` are
    refused with `422` naming the field.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (AddBookingListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddBookingListingPhotosResponse201 | Error]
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
    body: AddBookingListingPhotosBody,
    hotel_id: str | Unset = UNSET,

) -> AddBookingListingPhotosResponse201 | Error | None:
    """ Add photos to Booking.com

     Add 1–20 photos from hosted http(s) image URLs (JPEG or PNG) Booking.com downloads, each with
    optional `tag_ids`. Booking.com processes them in the background (seconds to minutes); they then
    appear in `GET …/photos`. Put one in this listing's room gallery with `PATCH …/photos` `{ photo_id,
    room_gallery: true }`, make it the main photo with `PUT …/photos/cover`, move it with `PUT
    …/photos/order`.

    Booking.com photos have no caption and Booking.com takes no image data: `caption` and `image` are
    refused with `422` naming the field.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (AddBookingListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddBookingListingPhotosResponse201 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
