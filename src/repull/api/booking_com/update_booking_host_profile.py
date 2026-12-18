from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.booking_host_profile_update import BookingHostProfileUpdate
from ...models.booking_host_profile_write_response import BookingHostProfileWriteResponse
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: BookingHostProfileUpdate,
    hotel_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["hotel_id"] = hotel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/booking/properties/{id}/host-profile".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | BookingHostProfileWriteResponse | Error | None:
    if response.status_code == 200:
        response_200 = BookingHostProfileWriteResponse.from_dict(response.json())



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
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | BookingHostProfileWriteResponse | Error]:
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
    body: BookingHostProfileUpdate,
    hotel_id: str | Unset = UNSET,

) -> Response[Any | BookingHostProfileWriteResponse | Error]:
    r""" Set a Booking.com property's host profile

     Change the host profile of one Booking.com property. Every field is optional: **fields you leave out
    stay as they are** on Booking.com, and so do message languages you leave out.

    - `nameOrCompany`, `isCompanyProfile`, `hostLocation` (`onsite` / `offsite`), `builtDate`,
    `renovatedDate`, `rentingSince` (dates as `YYYY-MM-DD`; Booking.com cannot clear a date once set).
    - `languagesSpoken`: Booking.com language codes, e.g. `[\"en-gb\", \"sv\"]`. Replaces the list; `[]`
    clears it.
    - `photoUrl`: an image URL Repull downloads and uploads as the host photo or company logo; `null`
    removes the photo.
    - `messages`: `{ \"aboutHost\": { \"en-gb\": \"…\", \"sv\": \"…\" }, \"neighbourhood\": { … } }`.
    Types: `aboutHost` (Booking.com `owner_info`), `neighbourhood` (`neighborhood_info`), `welcome`
    (`welcome_message`), `familyTips` (Booking.com family tips). One message per type and language, at
    most 2,000 characters. A language set to `null` or `\"\"` removes that message; a type set to `null`
    removes it in every language. Languages are Booking.com codes: `en-gb` or `en-us`, not `en`.

    Only what differs from Booking.com's current profile is sent, so repeating a request changes nothing
    (`changed: []`). The answer is the profile as Booking.com holds it afterwards, plus `changed`, the
    parts that were written.

    To apply the same profile to many properties, or all of them, use `PUT /v1/channels/booking/host-
    profile`.

    Refusals: `422 invalid_params` (checked before anything is sent; `valid_values` lists the accepted
    language codes), `422 photo_fetch_failed` (the photo URL could not be downloaded), `422
    booking_rejected` (Booking.com refused; `message` is its reason, `booking_ruid` its request id,
    `changed` what did land and `errors` each refused part), `403 listing_inactive`, `403
    insufficient_access`, `409 ambiguous_booking_mapping` (pass `?hotel_id=`), `422
    not_available_on_extranet`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (BookingHostProfileUpdate): Body of `PUT /v1/channels/booking/properties/{id}/host-
            profile`. Every field is optional; fields (and message languages) you leave out stay as
            they are.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BookingHostProfileWriteResponse | Error]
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
    body: BookingHostProfileUpdate,
    hotel_id: str | Unset = UNSET,

) -> Any | BookingHostProfileWriteResponse | Error | None:
    r""" Set a Booking.com property's host profile

     Change the host profile of one Booking.com property. Every field is optional: **fields you leave out
    stay as they are** on Booking.com, and so do message languages you leave out.

    - `nameOrCompany`, `isCompanyProfile`, `hostLocation` (`onsite` / `offsite`), `builtDate`,
    `renovatedDate`, `rentingSince` (dates as `YYYY-MM-DD`; Booking.com cannot clear a date once set).
    - `languagesSpoken`: Booking.com language codes, e.g. `[\"en-gb\", \"sv\"]`. Replaces the list; `[]`
    clears it.
    - `photoUrl`: an image URL Repull downloads and uploads as the host photo or company logo; `null`
    removes the photo.
    - `messages`: `{ \"aboutHost\": { \"en-gb\": \"…\", \"sv\": \"…\" }, \"neighbourhood\": { … } }`.
    Types: `aboutHost` (Booking.com `owner_info`), `neighbourhood` (`neighborhood_info`), `welcome`
    (`welcome_message`), `familyTips` (Booking.com family tips). One message per type and language, at
    most 2,000 characters. A language set to `null` or `\"\"` removes that message; a type set to `null`
    removes it in every language. Languages are Booking.com codes: `en-gb` or `en-us`, not `en`.

    Only what differs from Booking.com's current profile is sent, so repeating a request changes nothing
    (`changed: []`). The answer is the profile as Booking.com holds it afterwards, plus `changed`, the
    parts that were written.

    To apply the same profile to many properties, or all of them, use `PUT /v1/channels/booking/host-
    profile`.

    Refusals: `422 invalid_params` (checked before anything is sent; `valid_values` lists the accepted
    language codes), `422 photo_fetch_failed` (the photo URL could not be downloaded), `422
    booking_rejected` (Booking.com refused; `message` is its reason, `booking_ruid` its request id,
    `changed` what did land and `errors` each refused part), `403 listing_inactive`, `403
    insufficient_access`, `409 ambiguous_booking_mapping` (pass `?hotel_id=`), `422
    not_available_on_extranet`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (BookingHostProfileUpdate): Body of `PUT /v1/channels/booking/properties/{id}/host-
            profile`. Every field is optional; fields (and message languages) you leave out stay as
            they are.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BookingHostProfileWriteResponse | Error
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
    body: BookingHostProfileUpdate,
    hotel_id: str | Unset = UNSET,

) -> Response[Any | BookingHostProfileWriteResponse | Error]:
    r""" Set a Booking.com property's host profile

     Change the host profile of one Booking.com property. Every field is optional: **fields you leave out
    stay as they are** on Booking.com, and so do message languages you leave out.

    - `nameOrCompany`, `isCompanyProfile`, `hostLocation` (`onsite` / `offsite`), `builtDate`,
    `renovatedDate`, `rentingSince` (dates as `YYYY-MM-DD`; Booking.com cannot clear a date once set).
    - `languagesSpoken`: Booking.com language codes, e.g. `[\"en-gb\", \"sv\"]`. Replaces the list; `[]`
    clears it.
    - `photoUrl`: an image URL Repull downloads and uploads as the host photo or company logo; `null`
    removes the photo.
    - `messages`: `{ \"aboutHost\": { \"en-gb\": \"…\", \"sv\": \"…\" }, \"neighbourhood\": { … } }`.
    Types: `aboutHost` (Booking.com `owner_info`), `neighbourhood` (`neighborhood_info`), `welcome`
    (`welcome_message`), `familyTips` (Booking.com family tips). One message per type and language, at
    most 2,000 characters. A language set to `null` or `\"\"` removes that message; a type set to `null`
    removes it in every language. Languages are Booking.com codes: `en-gb` or `en-us`, not `en`.

    Only what differs from Booking.com's current profile is sent, so repeating a request changes nothing
    (`changed: []`). The answer is the profile as Booking.com holds it afterwards, plus `changed`, the
    parts that were written.

    To apply the same profile to many properties, or all of them, use `PUT /v1/channels/booking/host-
    profile`.

    Refusals: `422 invalid_params` (checked before anything is sent; `valid_values` lists the accepted
    language codes), `422 photo_fetch_failed` (the photo URL could not be downloaded), `422
    booking_rejected` (Booking.com refused; `message` is its reason, `booking_ruid` its request id,
    `changed` what did land and `errors` each refused part), `403 listing_inactive`, `403
    insufficient_access`, `409 ambiguous_booking_mapping` (pass `?hotel_id=`), `422
    not_available_on_extranet`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (BookingHostProfileUpdate): Body of `PUT /v1/channels/booking/properties/{id}/host-
            profile`. Every field is optional; fields (and message languages) you leave out stay as
            they are.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BookingHostProfileWriteResponse | Error]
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
    body: BookingHostProfileUpdate,
    hotel_id: str | Unset = UNSET,

) -> Any | BookingHostProfileWriteResponse | Error | None:
    r""" Set a Booking.com property's host profile

     Change the host profile of one Booking.com property. Every field is optional: **fields you leave out
    stay as they are** on Booking.com, and so do message languages you leave out.

    - `nameOrCompany`, `isCompanyProfile`, `hostLocation` (`onsite` / `offsite`), `builtDate`,
    `renovatedDate`, `rentingSince` (dates as `YYYY-MM-DD`; Booking.com cannot clear a date once set).
    - `languagesSpoken`: Booking.com language codes, e.g. `[\"en-gb\", \"sv\"]`. Replaces the list; `[]`
    clears it.
    - `photoUrl`: an image URL Repull downloads and uploads as the host photo or company logo; `null`
    removes the photo.
    - `messages`: `{ \"aboutHost\": { \"en-gb\": \"…\", \"sv\": \"…\" }, \"neighbourhood\": { … } }`.
    Types: `aboutHost` (Booking.com `owner_info`), `neighbourhood` (`neighborhood_info`), `welcome`
    (`welcome_message`), `familyTips` (Booking.com family tips). One message per type and language, at
    most 2,000 characters. A language set to `null` or `\"\"` removes that message; a type set to `null`
    removes it in every language. Languages are Booking.com codes: `en-gb` or `en-us`, not `en`.

    Only what differs from Booking.com's current profile is sent, so repeating a request changes nothing
    (`changed: []`). The answer is the profile as Booking.com holds it afterwards, plus `changed`, the
    parts that were written.

    To apply the same profile to many properties, or all of them, use `PUT /v1/channels/booking/host-
    profile`.

    Refusals: `422 invalid_params` (checked before anything is sent; `valid_values` lists the accepted
    language codes), `422 photo_fetch_failed` (the photo URL could not be downloaded), `422
    booking_rejected` (Booking.com refused; `message` is its reason, `booking_ruid` its request id,
    `changed` what did land and `errors` each refused part), `403 listing_inactive`, `403
    insufficient_access`, `409 ambiguous_booking_mapping` (pass `?hotel_id=`), `422
    not_available_on_extranet`.

    Args:
        id (int):
        hotel_id (str | Unset):
        body (BookingHostProfileUpdate): Body of `PUT /v1/channels/booking/properties/{id}/host-
            profile`. Every field is optional; fields (and message languages) you leave out stay as
            they are.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BookingHostProfileWriteResponse | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
hotel_id=hotel_id,

    )).parsed
