from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.booking_property_rename_request import BookingPropertyRenameRequest
from ...models.booking_property_rename_response import BookingPropertyRenameResponse
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: BookingPropertyRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/channels/booking/properties/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | BookingPropertyRenameResponse | Error | None:
    if response.status_code == 200:
        response_200 = BookingPropertyRenameResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | BookingPropertyRenameResponse | Error]:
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
    body: BookingPropertyRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> Response[Any | BookingPropertyRenameResponse | Error]:
    """ Rename a Booking.com property

     Change the property name guests see on Booking.com. Only the name is sent (Booking.com's Property
    API) — never rooms, prices or availability.

    `id` is a **Repull listing id**: the property is the one this listing is on (send `?hotel_id=` when
    it is on several; without it such a listing is refused with `409 ambiguous_booking_mapping`).

    The name is checked against Booking.com's rules before anything is sent: 3–255 characters, no emoji,
    none of `| < >`, and not all capitals (`422 invalid_params` naming `name`). Booking.com's own
    refusal comes back as `422 booking_rejected` with its reason. The property is read back and the name
    it now holds is returned; Repull's stored copy is updated. Sending the name it already has changes
    nothing (`changed: false`).

    To name a property when you create it, send `name` to `POST /v1/channels/booking/setup` `create-
    property`.

    Refusals: `422 invalid_params`, `422 booking_rejected`, `422 not_available_on_extranet` (property
    connected through the Extranet login), `409 ambiguous_booking_mapping`, `403 listing_inactive`, `404
    not_found`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (BookingPropertyRenameRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BookingPropertyRenameResponse | Error]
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
    body: BookingPropertyRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> Any | BookingPropertyRenameResponse | Error | None:
    """ Rename a Booking.com property

     Change the property name guests see on Booking.com. Only the name is sent (Booking.com's Property
    API) — never rooms, prices or availability.

    `id` is a **Repull listing id**: the property is the one this listing is on (send `?hotel_id=` when
    it is on several; without it such a listing is refused with `409 ambiguous_booking_mapping`).

    The name is checked against Booking.com's rules before anything is sent: 3–255 characters, no emoji,
    none of `| < >`, and not all capitals (`422 invalid_params` naming `name`). Booking.com's own
    refusal comes back as `422 booking_rejected` with its reason. The property is read back and the name
    it now holds is returned; Repull's stored copy is updated. Sending the name it already has changes
    nothing (`changed: false`).

    To name a property when you create it, send `name` to `POST /v1/channels/booking/setup` `create-
    property`.

    Refusals: `422 invalid_params`, `422 booking_rejected`, `422 not_available_on_extranet` (property
    connected through the Extranet login), `409 ambiguous_booking_mapping`, `403 listing_inactive`, `404
    not_found`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (BookingPropertyRenameRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BookingPropertyRenameResponse | Error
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
    body: BookingPropertyRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> Response[Any | BookingPropertyRenameResponse | Error]:
    """ Rename a Booking.com property

     Change the property name guests see on Booking.com. Only the name is sent (Booking.com's Property
    API) — never rooms, prices or availability.

    `id` is a **Repull listing id**: the property is the one this listing is on (send `?hotel_id=` when
    it is on several; without it such a listing is refused with `409 ambiguous_booking_mapping`).

    The name is checked against Booking.com's rules before anything is sent: 3–255 characters, no emoji,
    none of `| < >`, and not all capitals (`422 invalid_params` naming `name`). Booking.com's own
    refusal comes back as `422 booking_rejected` with its reason. The property is read back and the name
    it now holds is returned; Repull's stored copy is updated. Sending the name it already has changes
    nothing (`changed: false`).

    To name a property when you create it, send `name` to `POST /v1/channels/booking/setup` `create-
    property`.

    Refusals: `422 invalid_params`, `422 booking_rejected`, `422 not_available_on_extranet` (property
    connected through the Extranet login), `409 ambiguous_booking_mapping`, `403 listing_inactive`, `404
    not_found`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (BookingPropertyRenameRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BookingPropertyRenameResponse | Error]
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
    body: BookingPropertyRenameRequest,
    hotel_id: str | Unset = UNSET,

) -> Any | BookingPropertyRenameResponse | Error | None:
    """ Rename a Booking.com property

     Change the property name guests see on Booking.com. Only the name is sent (Booking.com's Property
    API) — never rooms, prices or availability.

    `id` is a **Repull listing id**: the property is the one this listing is on (send `?hotel_id=` when
    it is on several; without it such a listing is refused with `409 ambiguous_booking_mapping`).

    The name is checked against Booking.com's rules before anything is sent: 3–255 characters, no emoji,
    none of `| < >`, and not all capitals (`422 invalid_params` naming `name`). Booking.com's own
    refusal comes back as `422 booking_rejected` with its reason. The property is read back and the name
    it now holds is returned; Repull's stored copy is updated. Sending the name it already has changes
    nothing (`changed: false`).

    To name a property when you create it, send `name` to `POST /v1/channels/booking/setup` `create-
    property`.

    Refusals: `422 invalid_params`, `422 booking_rejected`, `422 not_available_on_extranet` (property
    connected through the Extranet login), `409 ambiguous_booking_mapping`, `403 listing_inactive`, `404
    not_found`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (BookingPropertyRenameRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BookingPropertyRenameResponse | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
