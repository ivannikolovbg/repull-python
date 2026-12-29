from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.booking_bulk_verify_hotels_request import BookingBulkVerifyHotelsRequest
from ...models.booking_bulk_verify_hotels_response import BookingBulkVerifyHotelsResponse
from ...models.booking_verify_hotel_request import BookingVerifyHotelRequest
from ...models.booking_verify_hotel_response import BookingVerifyHotelResponse
from ...models.error import Error
from typing import cast



def _get_kwargs(
    *,
    body: BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/connect/booking/verify",
    }

    
    if isinstance(body, BookingVerifyHotelRequest):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()



    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error | None:
    if response.status_code == 200:
        def _parse_response_200(data: object) -> BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = BookingVerifyHotelResponse.from_dict(data)



                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_1 = BookingBulkVerifyHotelsResponse.from_dict(data)



            return response_200_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())



        return response_410

    if response.status_code == 412:
        response_412 = Error.from_dict(response.json())



        return response_412

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest,

) -> Response[BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error]:
    """ Verify Booking.com Hotel IDs: one in a Connect session, or many with an API key

     Two ways to call it.

    **One Hotel ID in a Connect session** (`{ sessionId, hotelId }`, no API key): the manual-paste
    fallback that closes the hosted Booking.com claim flow. Call this after the customer completes Stage
    1 designation in their Booking Extranet (selecting our connectivity provider, named on the hosted
    Connect page) and pastes their Hotel ID into the hosted picker. Validates the hotel against
    Booking's property API, persists the connection, kicks off the room import, and transitions the
    Connect session to `awaiting_room_mapping`. The `sessionId` is the capability token. Sessions in any
    terminal state are rejected.

    **Many Hotel IDs with an API key** (`{ hotelIds: [...] }`, up to 25 per call): claims each property
    for the API key's workspace and answers `200` with one result per Hotel ID: `claimed`,
    `awaiting_designation`, `property_already_connected`, `not_found`, `invalid_format` or `error`. Each
    Hotel ID goes through the same two checks as the hosted claim: Booking.com has authorised us for the
    property, and no other workspace holds it. A property this workspace already holds answers `claimed`
    again (its rooms are re-imported). Each Hotel ID runs under its own Connect session (`sessionId` in
    its result), so its rooms are read and mapped with `GET /v1/connect/booking/rooms?sessionId=` and
    `POST /v1/connect/booking/map-rooms` exactly like a hosted claim. A Hotel ID still
    `awaiting_designation` is kept for 48 hours and connected automatically once Booking.com approves
    it.

    Args:
        body (BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest,

) -> BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error | None:
    """ Verify Booking.com Hotel IDs: one in a Connect session, or many with an API key

     Two ways to call it.

    **One Hotel ID in a Connect session** (`{ sessionId, hotelId }`, no API key): the manual-paste
    fallback that closes the hosted Booking.com claim flow. Call this after the customer completes Stage
    1 designation in their Booking Extranet (selecting our connectivity provider, named on the hosted
    Connect page) and pastes their Hotel ID into the hosted picker. Validates the hotel against
    Booking's property API, persists the connection, kicks off the room import, and transitions the
    Connect session to `awaiting_room_mapping`. The `sessionId` is the capability token. Sessions in any
    terminal state are rejected.

    **Many Hotel IDs with an API key** (`{ hotelIds: [...] }`, up to 25 per call): claims each property
    for the API key's workspace and answers `200` with one result per Hotel ID: `claimed`,
    `awaiting_designation`, `property_already_connected`, `not_found`, `invalid_format` or `error`. Each
    Hotel ID goes through the same two checks as the hosted claim: Booking.com has authorised us for the
    property, and no other workspace holds it. A property this workspace already holds answers `claimed`
    again (its rooms are re-imported). Each Hotel ID runs under its own Connect session (`sessionId` in
    its result), so its rooms are read and mapped with `GET /v1/connect/booking/rooms?sessionId=` and
    `POST /v1/connect/booking/map-rooms` exactly like a hosted claim. A Hotel ID still
    `awaiting_designation` is kept for 48 hours and connected automatically once Booking.com approves
    it.

    Args:
        body (BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest,

) -> Response[BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error]:
    """ Verify Booking.com Hotel IDs: one in a Connect session, or many with an API key

     Two ways to call it.

    **One Hotel ID in a Connect session** (`{ sessionId, hotelId }`, no API key): the manual-paste
    fallback that closes the hosted Booking.com claim flow. Call this after the customer completes Stage
    1 designation in their Booking Extranet (selecting our connectivity provider, named on the hosted
    Connect page) and pastes their Hotel ID into the hosted picker. Validates the hotel against
    Booking's property API, persists the connection, kicks off the room import, and transitions the
    Connect session to `awaiting_room_mapping`. The `sessionId` is the capability token. Sessions in any
    terminal state are rejected.

    **Many Hotel IDs with an API key** (`{ hotelIds: [...] }`, up to 25 per call): claims each property
    for the API key's workspace and answers `200` with one result per Hotel ID: `claimed`,
    `awaiting_designation`, `property_already_connected`, `not_found`, `invalid_format` or `error`. Each
    Hotel ID goes through the same two checks as the hosted claim: Booking.com has authorised us for the
    property, and no other workspace holds it. A property this workspace already holds answers `claimed`
    again (its rooms are re-imported). Each Hotel ID runs under its own Connect session (`sessionId` in
    its result), so its rooms are read and mapped with `GET /v1/connect/booking/rooms?sessionId=` and
    `POST /v1/connect/booking/map-rooms` exactly like a hosted claim. A Hotel ID still
    `awaiting_designation` is kept for 48 hours and connected automatically once Booking.com approves
    it.

    Args:
        body (BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest,

) -> BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error | None:
    """ Verify Booking.com Hotel IDs: one in a Connect session, or many with an API key

     Two ways to call it.

    **One Hotel ID in a Connect session** (`{ sessionId, hotelId }`, no API key): the manual-paste
    fallback that closes the hosted Booking.com claim flow. Call this after the customer completes Stage
    1 designation in their Booking Extranet (selecting our connectivity provider, named on the hosted
    Connect page) and pastes their Hotel ID into the hosted picker. Validates the hotel against
    Booking's property API, persists the connection, kicks off the room import, and transitions the
    Connect session to `awaiting_room_mapping`. The `sessionId` is the capability token. Sessions in any
    terminal state are rejected.

    **Many Hotel IDs with an API key** (`{ hotelIds: [...] }`, up to 25 per call): claims each property
    for the API key's workspace and answers `200` with one result per Hotel ID: `claimed`,
    `awaiting_designation`, `property_already_connected`, `not_found`, `invalid_format` or `error`. Each
    Hotel ID goes through the same two checks as the hosted claim: Booking.com has authorised us for the
    property, and no other workspace holds it. A property this workspace already holds answers `claimed`
    again (its rooms are re-imported). Each Hotel ID runs under its own Connect session (`sessionId` in
    its result), so its rooms are read and mapped with `GET /v1/connect/booking/rooms?sessionId=` and
    `POST /v1/connect/booking/map-rooms` exactly like a hosted claim. A Hotel ID still
    `awaiting_designation` is kept for 48 hours and connected automatically once Booking.com approves
    it.

    Args:
        body (BookingBulkVerifyHotelsRequest | BookingVerifyHotelRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BookingBulkVerifyHotelsResponse | BookingVerifyHotelResponse | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
