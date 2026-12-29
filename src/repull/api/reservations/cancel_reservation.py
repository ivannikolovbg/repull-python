from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.cancel_reservation_body import CancelReservationBody
from ...models.cancel_reservation_response_200 import CancelReservationResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: CancelReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(x_account_id, Unset):
        headers["X-Account-Id"] = x_account_id



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/reservations/{id}/cancel".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CancelReservationResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CancelReservationResponse200.from_dict(response.json())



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
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CancelReservationResponse200 | Error]:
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
    body: CancelReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Response[CancelReservationResponse200 | Error]:
    r""" Cancel a reservation

     Cancels a reservation where it lives.

    - **A booking managed in a connected PMS** (Mews, Cloudbeds, Hostaway, Guesty, Beds24, BookingSync,
    Lodgify, Smoobu, Hospitable, iGMS): cancelled in the PMS, then read back, so Repull and the PMS
    agree. No cancellation fee is charged. Lodgify *declines* the booking rather than deleting it.
    **OwnerRez's API cannot cancel** — `422 pms_write_unsupported`; cancel it in OwnerRez. `GET
    /v1/listings/{id}` → `capabilities.reservations.cancel` says which applies.
    - **Direct, website or owner bookings**: cancelled in Repull — the nights are released and
    `reservation.cancelled` fires.
    - **A channel booking** (Airbnb, Booking.com, Vrbo, tiket.com and every other channel), including
    one that came in through a PMS: `409 reservation_owned_by_channel`. Cancel it on the channel; the
    cancellation reaches Repull with the next sync.
    - **An Airbnb booking with `reasonCode`** (Airbnb connected directly, full access): cancelled **on
    Airbnb, as the host**, with that reason (`calendar_conflict`, `maintenance_issue`, `unable_to_host`,
    `other`). **Airbnb’s host cancellation penalties apply.** Only a confirmed booking can be cancelled
    this way (a pending request is declined: `POST /v1/reservations/{id}/decline`). Airbnb confirms by
    notification: the reservation reads `cancelled` and `reservation.cancelled` fires when it lands. The
    response says `cancelledIn: \"airbnb\"`, `status: \"cancellation_requested\"` and `channelCancelled:
    true` (a read right after still shows the booking until Airbnb's notification lands). Other channels
    with `reasonCode`: `422 channel_not_supported`. Without `reasonCode` nothing changes from the rules
    above.
    - **`\"dryRun\": true`** changes nothing anywhere. It answers where the reservation would be
    cancelled (`wouldCancelIn`: `airbnb`, `pms` or `repull`) or the refusal the real call would get
    (`refusal`), the cancellation policy, and `payoutAtStake` — what the booking pays you now (Airbnb:
    from Airbnb’s current pricing snapshot). `hostPenalty` is always `null`: Airbnb does not preview the
    host cancellation penalty.
    - **A channel booking with `\"scope\": \"repull\"`** (any channel connected directly: Airbnb,
    Booking.com, Vrbo, tiket.com and every other channel): cancelled **in Repull only**. For a guest who
    asked to cancel when the channel has not processed it yet. The nights reopen on your **other**
    channels; the booking stays on its own channel (which keeps those nights closed) until the channel
    cancels it. Later syncs that still show the booking as confirmed do not bring it back.
    `reservation.cancelled` fires with `cancelledIn: \"repull\"`; when the channel cancels it too, one
    more `reservation.cancelled` fires with `cancelledIn: \"channel\"` and the nights open on that
    channel as well. `channelBooking` in the response says where the nights were released. Changed your
    mind, or the guest kept the stay? `POST /v1/reservations/{id}/confirm` reinstates it. Not available
    for a channel booking that came in through a PMS (the PMS runs those channels' availability), nor
    for a block imported from an iCal feed (Repull cannot tell which channel holds it).

    Cancelling an already-cancelled reservation is not an error: the response carries `alreadyCancelled:
    true`.

    PMS integrations other than Mews and Cloudbeds are verified against the vendor's API documentation
    only.

    `X-Account-Id` restricts the reservation to one connected account. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (CancelReservationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelReservationResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,
x_account_id=x_account_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CancelReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> CancelReservationResponse200 | Error | None:
    r""" Cancel a reservation

     Cancels a reservation where it lives.

    - **A booking managed in a connected PMS** (Mews, Cloudbeds, Hostaway, Guesty, Beds24, BookingSync,
    Lodgify, Smoobu, Hospitable, iGMS): cancelled in the PMS, then read back, so Repull and the PMS
    agree. No cancellation fee is charged. Lodgify *declines* the booking rather than deleting it.
    **OwnerRez's API cannot cancel** — `422 pms_write_unsupported`; cancel it in OwnerRez. `GET
    /v1/listings/{id}` → `capabilities.reservations.cancel` says which applies.
    - **Direct, website or owner bookings**: cancelled in Repull — the nights are released and
    `reservation.cancelled` fires.
    - **A channel booking** (Airbnb, Booking.com, Vrbo, tiket.com and every other channel), including
    one that came in through a PMS: `409 reservation_owned_by_channel`. Cancel it on the channel; the
    cancellation reaches Repull with the next sync.
    - **An Airbnb booking with `reasonCode`** (Airbnb connected directly, full access): cancelled **on
    Airbnb, as the host**, with that reason (`calendar_conflict`, `maintenance_issue`, `unable_to_host`,
    `other`). **Airbnb’s host cancellation penalties apply.** Only a confirmed booking can be cancelled
    this way (a pending request is declined: `POST /v1/reservations/{id}/decline`). Airbnb confirms by
    notification: the reservation reads `cancelled` and `reservation.cancelled` fires when it lands. The
    response says `cancelledIn: \"airbnb\"`, `status: \"cancellation_requested\"` and `channelCancelled:
    true` (a read right after still shows the booking until Airbnb's notification lands). Other channels
    with `reasonCode`: `422 channel_not_supported`. Without `reasonCode` nothing changes from the rules
    above.
    - **`\"dryRun\": true`** changes nothing anywhere. It answers where the reservation would be
    cancelled (`wouldCancelIn`: `airbnb`, `pms` or `repull`) or the refusal the real call would get
    (`refusal`), the cancellation policy, and `payoutAtStake` — what the booking pays you now (Airbnb:
    from Airbnb’s current pricing snapshot). `hostPenalty` is always `null`: Airbnb does not preview the
    host cancellation penalty.
    - **A channel booking with `\"scope\": \"repull\"`** (any channel connected directly: Airbnb,
    Booking.com, Vrbo, tiket.com and every other channel): cancelled **in Repull only**. For a guest who
    asked to cancel when the channel has not processed it yet. The nights reopen on your **other**
    channels; the booking stays on its own channel (which keeps those nights closed) until the channel
    cancels it. Later syncs that still show the booking as confirmed do not bring it back.
    `reservation.cancelled` fires with `cancelledIn: \"repull\"`; when the channel cancels it too, one
    more `reservation.cancelled` fires with `cancelledIn: \"channel\"` and the nights open on that
    channel as well. `channelBooking` in the response says where the nights were released. Changed your
    mind, or the guest kept the stay? `POST /v1/reservations/{id}/confirm` reinstates it. Not available
    for a channel booking that came in through a PMS (the PMS runs those channels' availability), nor
    for a block imported from an iCal feed (Repull cannot tell which channel holds it).

    Cancelling an already-cancelled reservation is not an error: the response carries `alreadyCancelled:
    true`.

    PMS integrations other than Mews and Cloudbeds are verified against the vendor's API documentation
    only.

    `X-Account-Id` restricts the reservation to one connected account. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (CancelReservationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelReservationResponse200 | Error
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,
x_account_id=x_account_id,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CancelReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Response[CancelReservationResponse200 | Error]:
    r""" Cancel a reservation

     Cancels a reservation where it lives.

    - **A booking managed in a connected PMS** (Mews, Cloudbeds, Hostaway, Guesty, Beds24, BookingSync,
    Lodgify, Smoobu, Hospitable, iGMS): cancelled in the PMS, then read back, so Repull and the PMS
    agree. No cancellation fee is charged. Lodgify *declines* the booking rather than deleting it.
    **OwnerRez's API cannot cancel** — `422 pms_write_unsupported`; cancel it in OwnerRez. `GET
    /v1/listings/{id}` → `capabilities.reservations.cancel` says which applies.
    - **Direct, website or owner bookings**: cancelled in Repull — the nights are released and
    `reservation.cancelled` fires.
    - **A channel booking** (Airbnb, Booking.com, Vrbo, tiket.com and every other channel), including
    one that came in through a PMS: `409 reservation_owned_by_channel`. Cancel it on the channel; the
    cancellation reaches Repull with the next sync.
    - **An Airbnb booking with `reasonCode`** (Airbnb connected directly, full access): cancelled **on
    Airbnb, as the host**, with that reason (`calendar_conflict`, `maintenance_issue`, `unable_to_host`,
    `other`). **Airbnb’s host cancellation penalties apply.** Only a confirmed booking can be cancelled
    this way (a pending request is declined: `POST /v1/reservations/{id}/decline`). Airbnb confirms by
    notification: the reservation reads `cancelled` and `reservation.cancelled` fires when it lands. The
    response says `cancelledIn: \"airbnb\"`, `status: \"cancellation_requested\"` and `channelCancelled:
    true` (a read right after still shows the booking until Airbnb's notification lands). Other channels
    with `reasonCode`: `422 channel_not_supported`. Without `reasonCode` nothing changes from the rules
    above.
    - **`\"dryRun\": true`** changes nothing anywhere. It answers where the reservation would be
    cancelled (`wouldCancelIn`: `airbnb`, `pms` or `repull`) or the refusal the real call would get
    (`refusal`), the cancellation policy, and `payoutAtStake` — what the booking pays you now (Airbnb:
    from Airbnb’s current pricing snapshot). `hostPenalty` is always `null`: Airbnb does not preview the
    host cancellation penalty.
    - **A channel booking with `\"scope\": \"repull\"`** (any channel connected directly: Airbnb,
    Booking.com, Vrbo, tiket.com and every other channel): cancelled **in Repull only**. For a guest who
    asked to cancel when the channel has not processed it yet. The nights reopen on your **other**
    channels; the booking stays on its own channel (which keeps those nights closed) until the channel
    cancels it. Later syncs that still show the booking as confirmed do not bring it back.
    `reservation.cancelled` fires with `cancelledIn: \"repull\"`; when the channel cancels it too, one
    more `reservation.cancelled` fires with `cancelledIn: \"channel\"` and the nights open on that
    channel as well. `channelBooking` in the response says where the nights were released. Changed your
    mind, or the guest kept the stay? `POST /v1/reservations/{id}/confirm` reinstates it. Not available
    for a channel booking that came in through a PMS (the PMS runs those channels' availability), nor
    for a block imported from an iCal feed (Repull cannot tell which channel holds it).

    Cancelling an already-cancelled reservation is not an error: the response carries `alreadyCancelled:
    true`.

    PMS integrations other than Mews and Cloudbeds are verified against the vendor's API documentation
    only.

    `X-Account-Id` restricts the reservation to one connected account. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (CancelReservationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelReservationResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,
x_account_id=x_account_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CancelReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> CancelReservationResponse200 | Error | None:
    r""" Cancel a reservation

     Cancels a reservation where it lives.

    - **A booking managed in a connected PMS** (Mews, Cloudbeds, Hostaway, Guesty, Beds24, BookingSync,
    Lodgify, Smoobu, Hospitable, iGMS): cancelled in the PMS, then read back, so Repull and the PMS
    agree. No cancellation fee is charged. Lodgify *declines* the booking rather than deleting it.
    **OwnerRez's API cannot cancel** — `422 pms_write_unsupported`; cancel it in OwnerRez. `GET
    /v1/listings/{id}` → `capabilities.reservations.cancel` says which applies.
    - **Direct, website or owner bookings**: cancelled in Repull — the nights are released and
    `reservation.cancelled` fires.
    - **A channel booking** (Airbnb, Booking.com, Vrbo, tiket.com and every other channel), including
    one that came in through a PMS: `409 reservation_owned_by_channel`. Cancel it on the channel; the
    cancellation reaches Repull with the next sync.
    - **An Airbnb booking with `reasonCode`** (Airbnb connected directly, full access): cancelled **on
    Airbnb, as the host**, with that reason (`calendar_conflict`, `maintenance_issue`, `unable_to_host`,
    `other`). **Airbnb’s host cancellation penalties apply.** Only a confirmed booking can be cancelled
    this way (a pending request is declined: `POST /v1/reservations/{id}/decline`). Airbnb confirms by
    notification: the reservation reads `cancelled` and `reservation.cancelled` fires when it lands. The
    response says `cancelledIn: \"airbnb\"`, `status: \"cancellation_requested\"` and `channelCancelled:
    true` (a read right after still shows the booking until Airbnb's notification lands). Other channels
    with `reasonCode`: `422 channel_not_supported`. Without `reasonCode` nothing changes from the rules
    above.
    - **`\"dryRun\": true`** changes nothing anywhere. It answers where the reservation would be
    cancelled (`wouldCancelIn`: `airbnb`, `pms` or `repull`) or the refusal the real call would get
    (`refusal`), the cancellation policy, and `payoutAtStake` — what the booking pays you now (Airbnb:
    from Airbnb’s current pricing snapshot). `hostPenalty` is always `null`: Airbnb does not preview the
    host cancellation penalty.
    - **A channel booking with `\"scope\": \"repull\"`** (any channel connected directly: Airbnb,
    Booking.com, Vrbo, tiket.com and every other channel): cancelled **in Repull only**. For a guest who
    asked to cancel when the channel has not processed it yet. The nights reopen on your **other**
    channels; the booking stays on its own channel (which keeps those nights closed) until the channel
    cancels it. Later syncs that still show the booking as confirmed do not bring it back.
    `reservation.cancelled` fires with `cancelledIn: \"repull\"`; when the channel cancels it too, one
    more `reservation.cancelled` fires with `cancelledIn: \"channel\"` and the nights open on that
    channel as well. `channelBooking` in the response says where the nights were released. Changed your
    mind, or the guest kept the stay? `POST /v1/reservations/{id}/confirm` reinstates it. Not available
    for a channel booking that came in through a PMS (the PMS runs those channels' availability), nor
    for a block imported from an iCal feed (Repull cannot tell which channel holds it).

    Cancelling an already-cancelled reservation is not an error: the response carries `alreadyCancelled:
    true`.

    PMS integrations other than Mews and Cloudbeds are verified against the vendor's API documentation
    only.

    `X-Account-Id` restricts the reservation to one connected account. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (CancelReservationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelReservationResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,
x_account_id=x_account_id,

    )).parsed
