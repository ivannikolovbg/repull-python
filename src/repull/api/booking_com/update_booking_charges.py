from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_booking_charges_body import UpdateBookingChargesBody
from typing import cast



def _get_kwargs(
    *,
    body: UpdateBookingChargesBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/booking/charges",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBookingChargesBody,

) -> Response[Any | Error]:
    r""" Set Booking.com charges

     **Official Booking.com connection only (raw Booking.com data).** This writes through Booking.com's
    own charges API, which is available only on the official Booking.com connection. On an Extranet
    connection, change charges in the Booking.com Extranet. For a property connected through the
    Booking.com Extranet login it answers `422 not_available_on_extranet` with the endpoint to use
    instead.

    Set or remove extra charges (cleaning fee, pet fee, taxes …) on a Booking.com property. The body
    carries the target `property_id` and `charges` in Booking.com's Charges API shape: `{
    \"property_charges\": [...], \"room_charges\": [...] }`, each charge a `charge_key` (`type`,
    `guest_origin`, `travel_purpose`) and its `charge_periods`. The camelCase shape `GET` returns is
    accepted too, and a bare array is read as `property_charges`.

    **Only the charge types you name are changed.** Every other charge on the property is left as it is,
    so you do not need to resend charges you are not changing.

    **Removing a charge:** send the charge with `configuration: null` on each period to clear, using the
    `from` date `GET` returns for that period:

    ```json
    {\"property_id\":\"17734092\",\"charges\":{\"property_charges\":[{\"charge_key\":{\"type\":\"PETFEE\
    ",\"guest_origin\":\"ANY\",\"travel_purpose\":\"ANY\"},\"charge_periods\":[{\"applicable\":{\"from\"
    :\"2026-11-26\"},\"configuration\":null}]}]}}
    ```

    An amount of `0` and an empty `charge_periods` do not remove a charge — Booking.com refuses both,
    and so does this endpoint, with `422 invalid_params` naming the field. A write Booking.com refuses
    is `422 booking_rejected` with Booking.com's own reason.

    Modes Booking.com accepts on a write: `PER_STAY`, `PER_NIGHT`, `PER_PERSON_PER_STAY`,
    `PER_PERSON_PER_NIGHT`, `PERCENTAGE` (with `base`) and `INCALCULABLE`. There is no per-pet mode.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        body (UpdateBookingChargesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    client: AuthenticatedClient | Client,
    body: UpdateBookingChargesBody,

) -> Any | Error | None:
    r""" Set Booking.com charges

     **Official Booking.com connection only (raw Booking.com data).** This writes through Booking.com's
    own charges API, which is available only on the official Booking.com connection. On an Extranet
    connection, change charges in the Booking.com Extranet. For a property connected through the
    Booking.com Extranet login it answers `422 not_available_on_extranet` with the endpoint to use
    instead.

    Set or remove extra charges (cleaning fee, pet fee, taxes …) on a Booking.com property. The body
    carries the target `property_id` and `charges` in Booking.com's Charges API shape: `{
    \"property_charges\": [...], \"room_charges\": [...] }`, each charge a `charge_key` (`type`,
    `guest_origin`, `travel_purpose`) and its `charge_periods`. The camelCase shape `GET` returns is
    accepted too, and a bare array is read as `property_charges`.

    **Only the charge types you name are changed.** Every other charge on the property is left as it is,
    so you do not need to resend charges you are not changing.

    **Removing a charge:** send the charge with `configuration: null` on each period to clear, using the
    `from` date `GET` returns for that period:

    ```json
    {\"property_id\":\"17734092\",\"charges\":{\"property_charges\":[{\"charge_key\":{\"type\":\"PETFEE\
    ",\"guest_origin\":\"ANY\",\"travel_purpose\":\"ANY\"},\"charge_periods\":[{\"applicable\":{\"from\"
    :\"2026-11-26\"},\"configuration\":null}]}]}}
    ```

    An amount of `0` and an empty `charge_periods` do not remove a charge — Booking.com refuses both,
    and so does this endpoint, with `422 invalid_params` naming the field. A write Booking.com refuses
    is `422 booking_rejected` with Booking.com's own reason.

    Modes Booking.com accepts on a write: `PER_STAY`, `PER_NIGHT`, `PER_PERSON_PER_STAY`,
    `PER_PERSON_PER_NIGHT`, `PERCENTAGE` (with `base`) and `INCALCULABLE`. There is no per-pet mode.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        body (UpdateBookingChargesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBookingChargesBody,

) -> Response[Any | Error]:
    r""" Set Booking.com charges

     **Official Booking.com connection only (raw Booking.com data).** This writes through Booking.com's
    own charges API, which is available only on the official Booking.com connection. On an Extranet
    connection, change charges in the Booking.com Extranet. For a property connected through the
    Booking.com Extranet login it answers `422 not_available_on_extranet` with the endpoint to use
    instead.

    Set or remove extra charges (cleaning fee, pet fee, taxes …) on a Booking.com property. The body
    carries the target `property_id` and `charges` in Booking.com's Charges API shape: `{
    \"property_charges\": [...], \"room_charges\": [...] }`, each charge a `charge_key` (`type`,
    `guest_origin`, `travel_purpose`) and its `charge_periods`. The camelCase shape `GET` returns is
    accepted too, and a bare array is read as `property_charges`.

    **Only the charge types you name are changed.** Every other charge on the property is left as it is,
    so you do not need to resend charges you are not changing.

    **Removing a charge:** send the charge with `configuration: null` on each period to clear, using the
    `from` date `GET` returns for that period:

    ```json
    {\"property_id\":\"17734092\",\"charges\":{\"property_charges\":[{\"charge_key\":{\"type\":\"PETFEE\
    ",\"guest_origin\":\"ANY\",\"travel_purpose\":\"ANY\"},\"charge_periods\":[{\"applicable\":{\"from\"
    :\"2026-11-26\"},\"configuration\":null}]}]}}
    ```

    An amount of `0` and an empty `charge_periods` do not remove a charge — Booking.com refuses both,
    and so does this endpoint, with `422 invalid_params` naming the field. A write Booking.com refuses
    is `422 booking_rejected` with Booking.com's own reason.

    Modes Booking.com accepts on a write: `PER_STAY`, `PER_NIGHT`, `PER_PERSON_PER_STAY`,
    `PER_PERSON_PER_NIGHT`, `PERCENTAGE` (with `base`) and `INCALCULABLE`. There is no per-pet mode.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        body (UpdateBookingChargesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    client: AuthenticatedClient | Client,
    body: UpdateBookingChargesBody,

) -> Any | Error | None:
    r""" Set Booking.com charges

     **Official Booking.com connection only (raw Booking.com data).** This writes through Booking.com's
    own charges API, which is available only on the official Booking.com connection. On an Extranet
    connection, change charges in the Booking.com Extranet. For a property connected through the
    Booking.com Extranet login it answers `422 not_available_on_extranet` with the endpoint to use
    instead.

    Set or remove extra charges (cleaning fee, pet fee, taxes …) on a Booking.com property. The body
    carries the target `property_id` and `charges` in Booking.com's Charges API shape: `{
    \"property_charges\": [...], \"room_charges\": [...] }`, each charge a `charge_key` (`type`,
    `guest_origin`, `travel_purpose`) and its `charge_periods`. The camelCase shape `GET` returns is
    accepted too, and a bare array is read as `property_charges`.

    **Only the charge types you name are changed.** Every other charge on the property is left as it is,
    so you do not need to resend charges you are not changing.

    **Removing a charge:** send the charge with `configuration: null` on each period to clear, using the
    `from` date `GET` returns for that period:

    ```json
    {\"property_id\":\"17734092\",\"charges\":{\"property_charges\":[{\"charge_key\":{\"type\":\"PETFEE\
    ",\"guest_origin\":\"ANY\",\"travel_purpose\":\"ANY\"},\"charge_periods\":[{\"applicable\":{\"from\"
    :\"2026-11-26\"},\"configuration\":null}]}]}}
    ```

    An amount of `0` and an empty `charge_periods` do not remove a charge — Booking.com refuses both,
    and so does this endpoint, with `422 invalid_params` naming the field. A write Booking.com refuses
    is `422 booking_rejected` with Booking.com's own reason.

    Modes Booking.com accepts on a write: `PER_STAY`, `PER_NIGHT`, `PER_PERSON_PER_STAY`,
    `PER_PERSON_PER_NIGHT`, `PERCENTAGE` (with `base`) and `INCALCULABLE`. There is no per-pet mode.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        body (UpdateBookingChargesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
