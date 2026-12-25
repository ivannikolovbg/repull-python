from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_booking_listing_photos_response_200 import DeleteBookingListingPhotosResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    hotel_id: str | Unset = UNSET,
    photo_id: str,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id

    params["photoId"] = photo_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/channels/booking/listings/{id}/photos".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DeleteBookingListingPhotosResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteBookingListingPhotosResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DeleteBookingListingPhotosResponse200 | Error]:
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
    hotel_id: str | Unset = UNSET,
    photo_id: str,

) -> Response[DeleteBookingListingPhotosResponse200 | Error]:
    """ Delete Booking.com photos

     Delete photos by `photoId` (comma-separated for several). A photo is deleted from the PROPERTY, so
    from every room's gallery too. Every id is checked first: one that is not on the property refuses
    the whole call with `404` and nothing is deleted. Booking.com refuses to delete the main photo while
    the property is open — set another one with `PUT …/photos/cover` first. Each photo is reported; some
    refused is `200` with `errors`, all refused is `422 booking_rejected`.

    Booking.com keeps photos per PROPERTY; each room — the unit a Repull listing is mapped to — has its
    own gallery drawn from them. So every photo of the property is listed, and `inRoomGallery` marks the
    ones in this listing's room gallery (Expedia's `onRoomType`). Photo ids are the `id`s of `GET
    …/photos`; a photo that is not on this listing's property is refused with `404` before anything is
    sent.

    Args:
        id (int):
        hotel_id (str | Unset):
        photo_id (str):  Example: k3X5bSaBQFQ.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteBookingListingPhotosResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
hotel_id=hotel_id,
photo_id=photo_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    hotel_id: str | Unset = UNSET,
    photo_id: str,

) -> DeleteBookingListingPhotosResponse200 | Error | None:
    """ Delete Booking.com photos

     Delete photos by `photoId` (comma-separated for several). A photo is deleted from the PROPERTY, so
    from every room's gallery too. Every id is checked first: one that is not on the property refuses
    the whole call with `404` and nothing is deleted. Booking.com refuses to delete the main photo while
    the property is open — set another one with `PUT …/photos/cover` first. Each photo is reported; some
    refused is `200` with `errors`, all refused is `422 booking_rejected`.

    Booking.com keeps photos per PROPERTY; each room — the unit a Repull listing is mapped to — has its
    own gallery drawn from them. So every photo of the property is listed, and `inRoomGallery` marks the
    ones in this listing's room gallery (Expedia's `onRoomType`). Photo ids are the `id`s of `GET
    …/photos`; a photo that is not on this listing's property is refused with `404` before anything is
    sent.

    Args:
        id (int):
        hotel_id (str | Unset):
        photo_id (str):  Example: k3X5bSaBQFQ.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteBookingListingPhotosResponse200 | Error
     """


    return sync_detailed(
        id=id,
client=client,
hotel_id=hotel_id,
photo_id=photo_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    hotel_id: str | Unset = UNSET,
    photo_id: str,

) -> Response[DeleteBookingListingPhotosResponse200 | Error]:
    """ Delete Booking.com photos

     Delete photos by `photoId` (comma-separated for several). A photo is deleted from the PROPERTY, so
    from every room's gallery too. Every id is checked first: one that is not on the property refuses
    the whole call with `404` and nothing is deleted. Booking.com refuses to delete the main photo while
    the property is open — set another one with `PUT …/photos/cover` first. Each photo is reported; some
    refused is `200` with `errors`, all refused is `422 booking_rejected`.

    Booking.com keeps photos per PROPERTY; each room — the unit a Repull listing is mapped to — has its
    own gallery drawn from them. So every photo of the property is listed, and `inRoomGallery` marks the
    ones in this listing's room gallery (Expedia's `onRoomType`). Photo ids are the `id`s of `GET
    …/photos`; a photo that is not on this listing's property is refused with `404` before anything is
    sent.

    Args:
        id (int):
        hotel_id (str | Unset):
        photo_id (str):  Example: k3X5bSaBQFQ.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteBookingListingPhotosResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
hotel_id=hotel_id,
photo_id=photo_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    hotel_id: str | Unset = UNSET,
    photo_id: str,

) -> DeleteBookingListingPhotosResponse200 | Error | None:
    """ Delete Booking.com photos

     Delete photos by `photoId` (comma-separated for several). A photo is deleted from the PROPERTY, so
    from every room's gallery too. Every id is checked first: one that is not on the property refuses
    the whole call with `404` and nothing is deleted. Booking.com refuses to delete the main photo while
    the property is open — set another one with `PUT …/photos/cover` first. Each photo is reported; some
    refused is `200` with `errors`, all refused is `422 booking_rejected`.

    Booking.com keeps photos per PROPERTY; each room — the unit a Repull listing is mapped to — has its
    own gallery drawn from them. So every photo of the property is listed, and `inRoomGallery` marks the
    ones in this listing's room gallery (Expedia's `onRoomType`). Photo ids are the `id`s of `GET
    …/photos`; a photo that is not on this listing's property is refused with `404` before anything is
    sent.

    Args:
        id (int):
        hotel_id (str | Unset):
        photo_id (str):  Example: k3X5bSaBQFQ.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteBookingListingPhotosResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
hotel_id=hotel_id,
photo_id=photo_id,

    )).parsed
