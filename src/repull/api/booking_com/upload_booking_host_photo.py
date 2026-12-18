from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.booking_host_photo_response import BookingHostPhotoResponse
from ...models.error import Error
from ...models.upload_booking_host_photo_body import UploadBookingHostPhotoBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UploadBookingHostPhotoBody,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/booking/properties/{id}/host-profile/photo".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | BookingHostPhotoResponse | Error | None:
    if response.status_code == 200:
        response_200 = BookingHostPhotoResponse.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | BookingHostPhotoResponse | Error]:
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
    body: UploadBookingHostPhotoBody,
    hotel_id: str | Unset = UNSET,

) -> Response[Any | BookingHostPhotoResponse | Error]:
    r""" Upload a Booking.com host photo or company logo

     Set the host photo (or company logo) on one Booking.com property's host profile. Send the image's
    URL: Repull downloads it and uploads it to Booking.com, replacing the current photo. JPEG or PNG at
    a public URL, up to 15 MB; Booking.com refuses images that are too small (`422 booking_rejected`,
    \"image pixel size too small\"). For a file on your machine, get a URL first with `POST
    /v1/listings/{id}/photos/upload-url`.

    `photoUrl` in the answer is Booking.com's own copy, resized by Booking.com.

    The same can be done with `photoUrl` on `PUT …/host-profile`, or for many properties with `PUT
    /v1/channels/booking/host-profile`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UploadBookingHostPhotoBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BookingHostPhotoResponse | Error]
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
    body: UploadBookingHostPhotoBody,
    hotel_id: str | Unset = UNSET,

) -> Any | BookingHostPhotoResponse | Error | None:
    r""" Upload a Booking.com host photo or company logo

     Set the host photo (or company logo) on one Booking.com property's host profile. Send the image's
    URL: Repull downloads it and uploads it to Booking.com, replacing the current photo. JPEG or PNG at
    a public URL, up to 15 MB; Booking.com refuses images that are too small (`422 booking_rejected`,
    \"image pixel size too small\"). For a file on your machine, get a URL first with `POST
    /v1/listings/{id}/photos/upload-url`.

    `photoUrl` in the answer is Booking.com's own copy, resized by Booking.com.

    The same can be done with `photoUrl` on `PUT …/host-profile`, or for many properties with `PUT
    /v1/channels/booking/host-profile`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UploadBookingHostPhotoBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BookingHostPhotoResponse | Error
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
    body: UploadBookingHostPhotoBody,
    hotel_id: str | Unset = UNSET,

) -> Response[Any | BookingHostPhotoResponse | Error]:
    r""" Upload a Booking.com host photo or company logo

     Set the host photo (or company logo) on one Booking.com property's host profile. Send the image's
    URL: Repull downloads it and uploads it to Booking.com, replacing the current photo. JPEG or PNG at
    a public URL, up to 15 MB; Booking.com refuses images that are too small (`422 booking_rejected`,
    \"image pixel size too small\"). For a file on your machine, get a URL first with `POST
    /v1/listings/{id}/photos/upload-url`.

    `photoUrl` in the answer is Booking.com's own copy, resized by Booking.com.

    The same can be done with `photoUrl` on `PUT …/host-profile`, or for many properties with `PUT
    /v1/channels/booking/host-profile`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UploadBookingHostPhotoBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BookingHostPhotoResponse | Error]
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
    body: UploadBookingHostPhotoBody,
    hotel_id: str | Unset = UNSET,

) -> Any | BookingHostPhotoResponse | Error | None:
    r""" Upload a Booking.com host photo or company logo

     Set the host photo (or company logo) on one Booking.com property's host profile. Send the image's
    URL: Repull downloads it and uploads it to Booking.com, replacing the current photo. JPEG or PNG at
    a public URL, up to 15 MB; Booking.com refuses images that are too small (`422 booking_rejected`,
    \"image pixel size too small\"). For a file on your machine, get a URL first with `POST
    /v1/listings/{id}/photos/upload-url`.

    `photoUrl` in the answer is Booking.com's own copy, resized by Booking.com.

    The same can be done with `photoUrl` on `PUT …/host-profile`, or for many properties with `PUT
    /v1/channels/booking/host-profile`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (UploadBookingHostPhotoBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BookingHostPhotoResponse | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
