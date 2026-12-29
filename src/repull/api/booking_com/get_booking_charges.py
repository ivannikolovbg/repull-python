from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_booking_charges_response_200 import GetBookingChargesResponse200
from typing import cast



def _get_kwargs(
    *,
    property_id: str,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["property_id"] = property_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/booking/charges",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetBookingChargesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetBookingChargesResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetBookingChargesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    property_id: str,

) -> Response[Error | GetBookingChargesResponse200]:
    r""" Get Booking.com charges

     **Official Booking.com connection only (raw Booking.com data).** This reads Booking.com's own
    charges API, which is available only on the official Booking.com connection; there is no unified
    equivalent. What a guest was charged on a stay is in the reservation's price breakdown on `GET
    /v1/reservations/{id}`. For a property connected through the Booking.com Extranet login it answers
    `422 not_available_on_extranet` with the endpoint to use instead.

    Fetch the extra-charge set (cleaning fee, resort fee, city tax, etc.) configured for a Booking.com
    property. Pass the Booking.com `property_id` as a query param — required.

    The answer is Booking.com's envelope as before (`data.propertyCharges`, `data.roomCharges`,
    `errors`, `warnings`, `meta`) with `data.propertyId` and `data.currency` added: the property's
    Booking.com currency, in which every fixed `amount.value` is charged (`null` when Booking.com has
    not reported it yet). Each charge keeps Booking.com's structure (`chargeKey` + `chargePeriods`), so
    one read here can be sent back to `PUT` as is.

    A property whose access Booking.com withdrew (Booking.com 403, code 497 \"Authorization error\")
    answers `403 connection_reauth_required`: reconnect it with `POST /v1/connect/booking`; retrying
    will not help.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        property_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetBookingChargesResponse200]
     """


    kwargs = _get_kwargs(
        property_id=property_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    property_id: str,

) -> Error | GetBookingChargesResponse200 | None:
    r""" Get Booking.com charges

     **Official Booking.com connection only (raw Booking.com data).** This reads Booking.com's own
    charges API, which is available only on the official Booking.com connection; there is no unified
    equivalent. What a guest was charged on a stay is in the reservation's price breakdown on `GET
    /v1/reservations/{id}`. For a property connected through the Booking.com Extranet login it answers
    `422 not_available_on_extranet` with the endpoint to use instead.

    Fetch the extra-charge set (cleaning fee, resort fee, city tax, etc.) configured for a Booking.com
    property. Pass the Booking.com `property_id` as a query param — required.

    The answer is Booking.com's envelope as before (`data.propertyCharges`, `data.roomCharges`,
    `errors`, `warnings`, `meta`) with `data.propertyId` and `data.currency` added: the property's
    Booking.com currency, in which every fixed `amount.value` is charged (`null` when Booking.com has
    not reported it yet). Each charge keeps Booking.com's structure (`chargeKey` + `chargePeriods`), so
    one read here can be sent back to `PUT` as is.

    A property whose access Booking.com withdrew (Booking.com 403, code 497 \"Authorization error\")
    answers `403 connection_reauth_required`: reconnect it with `POST /v1/connect/booking`; retrying
    will not help.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        property_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetBookingChargesResponse200
     """


    return sync_detailed(
        client=client,
property_id=property_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    property_id: str,

) -> Response[Error | GetBookingChargesResponse200]:
    r""" Get Booking.com charges

     **Official Booking.com connection only (raw Booking.com data).** This reads Booking.com's own
    charges API, which is available only on the official Booking.com connection; there is no unified
    equivalent. What a guest was charged on a stay is in the reservation's price breakdown on `GET
    /v1/reservations/{id}`. For a property connected through the Booking.com Extranet login it answers
    `422 not_available_on_extranet` with the endpoint to use instead.

    Fetch the extra-charge set (cleaning fee, resort fee, city tax, etc.) configured for a Booking.com
    property. Pass the Booking.com `property_id` as a query param — required.

    The answer is Booking.com's envelope as before (`data.propertyCharges`, `data.roomCharges`,
    `errors`, `warnings`, `meta`) with `data.propertyId` and `data.currency` added: the property's
    Booking.com currency, in which every fixed `amount.value` is charged (`null` when Booking.com has
    not reported it yet). Each charge keeps Booking.com's structure (`chargeKey` + `chargePeriods`), so
    one read here can be sent back to `PUT` as is.

    A property whose access Booking.com withdrew (Booking.com 403, code 497 \"Authorization error\")
    answers `403 connection_reauth_required`: reconnect it with `POST /v1/connect/booking`; retrying
    will not help.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        property_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetBookingChargesResponse200]
     """


    kwargs = _get_kwargs(
        property_id=property_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    property_id: str,

) -> Error | GetBookingChargesResponse200 | None:
    r""" Get Booking.com charges

     **Official Booking.com connection only (raw Booking.com data).** This reads Booking.com's own
    charges API, which is available only on the official Booking.com connection; there is no unified
    equivalent. What a guest was charged on a stay is in the reservation's price breakdown on `GET
    /v1/reservations/{id}`. For a property connected through the Booking.com Extranet login it answers
    `422 not_available_on_extranet` with the endpoint to use instead.

    Fetch the extra-charge set (cleaning fee, resort fee, city tax, etc.) configured for a Booking.com
    property. Pass the Booking.com `property_id` as a query param — required.

    The answer is Booking.com's envelope as before (`data.propertyCharges`, `data.roomCharges`,
    `errors`, `warnings`, `meta`) with `data.propertyId` and `data.currency` added: the property's
    Booking.com currency, in which every fixed `amount.value` is charged (`null` when Booking.com has
    not reported it yet). Each charge keeps Booking.com's structure (`chargeKey` + `chargePeriods`), so
    one read here can be sent back to `PUT` as is.

    A property whose access Booking.com withdrew (Booking.com 403, code 497 \"Authorization error\")
    answers `403 connection_reauth_required`: reconnect it with `POST /v1/connect/booking`; retrying
    will not help.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        property_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetBookingChargesResponse200
     """


    return (await asyncio_detailed(
        client=client,
property_id=property_id,

    )).parsed
