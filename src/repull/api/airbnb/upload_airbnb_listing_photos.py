from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.upload_airbnb_listing_photos_body import UploadAirbnbListingPhotosBody
from ...models.upload_airbnb_listing_photos_response_201_item import UploadAirbnbListingPhotosResponse201Item
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: UploadAirbnbListingPhotosBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/airbnb/listings/{id}/photos".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | list[UploadAirbnbListingPhotosResponse201Item] | None:
    if response.status_code == 201:
        response_201 = []
        _response_201 = response.json()
        for response_201_item_data in (_response_201):
            response_201_item = UploadAirbnbListingPhotosResponse201Item.from_dict(response_201_item_data)



            response_201.append(response_201_item)

        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | list[UploadAirbnbListingPhotosResponse201Item]]:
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
    body: UploadAirbnbListingPhotosBody,

) -> Response[Error | list[UploadAirbnbListingPhotosResponse201Item]]:
    """ Upload photos to Airbnb

     Upload one or more photos to an Airbnb listing.

    `image` is base64 image DATA, not a url — a `data:image/jpeg;base64,…` prefix is accepted and
    stripped, and the decoded image must be under 25 MB. (This operation previously documented public
    image urls that Airbnb would fetch. It never did: a url arrived at Airbnb as a ~60-byte image.)

    The answer is `201` with one entry per uploaded photo, in the order sent, each carrying the new
    photo's `id` — the `photo_id` that `PATCH /photos`, `PUT /photos/order`, `PUT /photos/cover` and
    `DELETE /photos` take, and the `photoAirbnbId` that `GET /photos` shows. `room_id` (`roomId` from
    `GET /rooms`) files the photo under that room on upload; the answer shows it as `roomId`. `existing:
    true` means Airbnb already had this exact image on the listing, so no copy was made and `id` is that
    photo's. When a requested `sort_order` could not be set, the photo is still uploaded and its entry
    carries `sortOrderError` with Airbnb's reason. The uploaded photos appear in `GET /photos` after the
    next sync; caption, order and room can be changed straight away with `PATCH /photos`, `PUT
    /photos/order` and `PUT /photos/cover` using the returned `id`.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):
        body (UploadAirbnbListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[UploadAirbnbListingPhotosResponse201Item]]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadAirbnbListingPhotosBody,

) -> Error | list[UploadAirbnbListingPhotosResponse201Item] | None:
    """ Upload photos to Airbnb

     Upload one or more photos to an Airbnb listing.

    `image` is base64 image DATA, not a url — a `data:image/jpeg;base64,…` prefix is accepted and
    stripped, and the decoded image must be under 25 MB. (This operation previously documented public
    image urls that Airbnb would fetch. It never did: a url arrived at Airbnb as a ~60-byte image.)

    The answer is `201` with one entry per uploaded photo, in the order sent, each carrying the new
    photo's `id` — the `photo_id` that `PATCH /photos`, `PUT /photos/order`, `PUT /photos/cover` and
    `DELETE /photos` take, and the `photoAirbnbId` that `GET /photos` shows. `room_id` (`roomId` from
    `GET /rooms`) files the photo under that room on upload; the answer shows it as `roomId`. `existing:
    true` means Airbnb already had this exact image on the listing, so no copy was made and `id` is that
    photo's. When a requested `sort_order` could not be set, the photo is still uploaded and its entry
    carries `sortOrderError` with Airbnb's reason. The uploaded photos appear in `GET /photos` after the
    next sync; caption, order and room can be changed straight away with `PATCH /photos`, `PUT
    /photos/order` and `PUT /photos/cover` using the returned `id`.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):
        body (UploadAirbnbListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[UploadAirbnbListingPhotosResponse201Item]
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadAirbnbListingPhotosBody,

) -> Response[Error | list[UploadAirbnbListingPhotosResponse201Item]]:
    """ Upload photos to Airbnb

     Upload one or more photos to an Airbnb listing.

    `image` is base64 image DATA, not a url — a `data:image/jpeg;base64,…` prefix is accepted and
    stripped, and the decoded image must be under 25 MB. (This operation previously documented public
    image urls that Airbnb would fetch. It never did: a url arrived at Airbnb as a ~60-byte image.)

    The answer is `201` with one entry per uploaded photo, in the order sent, each carrying the new
    photo's `id` — the `photo_id` that `PATCH /photos`, `PUT /photos/order`, `PUT /photos/cover` and
    `DELETE /photos` take, and the `photoAirbnbId` that `GET /photos` shows. `room_id` (`roomId` from
    `GET /rooms`) files the photo under that room on upload; the answer shows it as `roomId`. `existing:
    true` means Airbnb already had this exact image on the listing, so no copy was made and `id` is that
    photo's. When a requested `sort_order` could not be set, the photo is still uploaded and its entry
    carries `sortOrderError` with Airbnb's reason. The uploaded photos appear in `GET /photos` after the
    next sync; caption, order and room can be changed straight away with `PATCH /photos`, `PUT
    /photos/order` and `PUT /photos/cover` using the returned `id`.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):
        body (UploadAirbnbListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[UploadAirbnbListingPhotosResponse201Item]]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadAirbnbListingPhotosBody,

) -> Error | list[UploadAirbnbListingPhotosResponse201Item] | None:
    """ Upload photos to Airbnb

     Upload one or more photos to an Airbnb listing.

    `image` is base64 image DATA, not a url — a `data:image/jpeg;base64,…` prefix is accepted and
    stripped, and the decoded image must be under 25 MB. (This operation previously documented public
    image urls that Airbnb would fetch. It never did: a url arrived at Airbnb as a ~60-byte image.)

    The answer is `201` with one entry per uploaded photo, in the order sent, each carrying the new
    photo's `id` — the `photo_id` that `PATCH /photos`, `PUT /photos/order`, `PUT /photos/cover` and
    `DELETE /photos` take, and the `photoAirbnbId` that `GET /photos` shows. `room_id` (`roomId` from
    `GET /rooms`) files the photo under that room on upload; the answer shows it as `roomId`. `existing:
    true` means Airbnb already had this exact image on the listing, so no copy was made and `id` is that
    photo's. When a requested `sort_order` could not be set, the photo is still uploaded and its entry
    carries `sortOrderError` with Airbnb's reason. The uploaded photos appear in `GET /photos` after the
    next sync; caption, order and room can be changed straight away with `PATCH /photos`, `PUT
    /photos/order` and `PUT /photos/cover` using the returned `id`.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (str):
        body (UploadAirbnbListingPhotosBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[UploadAirbnbListingPhotosResponse201Item]
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
