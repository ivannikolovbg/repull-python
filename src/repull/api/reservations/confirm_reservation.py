from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.confirm_reservation_body import ConfirmReservationBody
from ...models.confirm_reservation_response_200 import ConfirmReservationResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ConfirmReservationBody | Unset = UNSET,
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
        "url": "/v1/reservations/{id}/confirm".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ConfirmReservationResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = ConfirmReservationResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ConfirmReservationResponse200 | Error]:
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
    body: ConfirmReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Response[ConfirmReservationResponse200 | Error]:
    r""" Confirm a reservation cancelled in Repull

     Reinstates a reservation that was cancelled **in Repull**: a channel booking cancelled with `POST
    /v1/reservations/{id}/cancel` `{\"scope\":\"repull\"}` (Airbnb, Booking.com, Vrbo, tiket.com and
    every other channel), or a direct, website or owner booking cancelled in Repull. For when the guest
    kept the stay after all, or the cancellation was a mistake.

    - The booking goes back to the status it had before the cancellation.
    - Its nights close again in Repull and on every connected channel (`channels` says where).
    - Channel syncs apply to it normally again: a later cancellation by the channel cancels it as usual.
    - `reservation.updated` fires with `previousAttributes.status: \"cancelled\"` and `confirmedIn:
    \"repull\"`.

    **Refused, nothing changed:**
    - `409 reservation_dates_taken` — another booking now holds some of the nights; `conflicts` lists
    them. Confirming would double-book, and there is no override.
    - `409 reservation_not_confirmable` — the booking was not cancelled in Repull: the channel cancelled
    it (`reason: cancelled_by_channel`), the channel has cancelled it too since
    (`channel_cancelled_too`), or a PMS cancelled it — restore it in the PMS (`cancelled_in_pms`). Also
    a booking that is not cancelled and not confirmed, such as a booking request (`not_cancelled`;
    answer it with accept or decline).

    Money is not re-charged: a refund made when it was cancelled stays refunded. Confirming a
    reservation that is already confirmed is not an error: the response carries `alreadyConfirmed:
    true`.

    `X-Account-Id` restricts the reservation to one connected account. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ConfirmReservationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmReservationResponse200 | Error]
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
    body: ConfirmReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> ConfirmReservationResponse200 | Error | None:
    r""" Confirm a reservation cancelled in Repull

     Reinstates a reservation that was cancelled **in Repull**: a channel booking cancelled with `POST
    /v1/reservations/{id}/cancel` `{\"scope\":\"repull\"}` (Airbnb, Booking.com, Vrbo, tiket.com and
    every other channel), or a direct, website or owner booking cancelled in Repull. For when the guest
    kept the stay after all, or the cancellation was a mistake.

    - The booking goes back to the status it had before the cancellation.
    - Its nights close again in Repull and on every connected channel (`channels` says where).
    - Channel syncs apply to it normally again: a later cancellation by the channel cancels it as usual.
    - `reservation.updated` fires with `previousAttributes.status: \"cancelled\"` and `confirmedIn:
    \"repull\"`.

    **Refused, nothing changed:**
    - `409 reservation_dates_taken` — another booking now holds some of the nights; `conflicts` lists
    them. Confirming would double-book, and there is no override.
    - `409 reservation_not_confirmable` — the booking was not cancelled in Repull: the channel cancelled
    it (`reason: cancelled_by_channel`), the channel has cancelled it too since
    (`channel_cancelled_too`), or a PMS cancelled it — restore it in the PMS (`cancelled_in_pms`). Also
    a booking that is not cancelled and not confirmed, such as a booking request (`not_cancelled`;
    answer it with accept or decline).

    Money is not re-charged: a refund made when it was cancelled stays refunded. Confirming a
    reservation that is already confirmed is not an error: the response carries `alreadyConfirmed:
    true`.

    `X-Account-Id` restricts the reservation to one connected account. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ConfirmReservationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmReservationResponse200 | Error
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
    body: ConfirmReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Response[ConfirmReservationResponse200 | Error]:
    r""" Confirm a reservation cancelled in Repull

     Reinstates a reservation that was cancelled **in Repull**: a channel booking cancelled with `POST
    /v1/reservations/{id}/cancel` `{\"scope\":\"repull\"}` (Airbnb, Booking.com, Vrbo, tiket.com and
    every other channel), or a direct, website or owner booking cancelled in Repull. For when the guest
    kept the stay after all, or the cancellation was a mistake.

    - The booking goes back to the status it had before the cancellation.
    - Its nights close again in Repull and on every connected channel (`channels` says where).
    - Channel syncs apply to it normally again: a later cancellation by the channel cancels it as usual.
    - `reservation.updated` fires with `previousAttributes.status: \"cancelled\"` and `confirmedIn:
    \"repull\"`.

    **Refused, nothing changed:**
    - `409 reservation_dates_taken` — another booking now holds some of the nights; `conflicts` lists
    them. Confirming would double-book, and there is no override.
    - `409 reservation_not_confirmable` — the booking was not cancelled in Repull: the channel cancelled
    it (`reason: cancelled_by_channel`), the channel has cancelled it too since
    (`channel_cancelled_too`), or a PMS cancelled it — restore it in the PMS (`cancelled_in_pms`). Also
    a booking that is not cancelled and not confirmed, such as a booking request (`not_cancelled`;
    answer it with accept or decline).

    Money is not re-charged: a refund made when it was cancelled stays refunded. Confirming a
    reservation that is already confirmed is not an error: the response carries `alreadyConfirmed:
    true`.

    `X-Account-Id` restricts the reservation to one connected account. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ConfirmReservationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmReservationResponse200 | Error]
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
    body: ConfirmReservationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> ConfirmReservationResponse200 | Error | None:
    r""" Confirm a reservation cancelled in Repull

     Reinstates a reservation that was cancelled **in Repull**: a channel booking cancelled with `POST
    /v1/reservations/{id}/cancel` `{\"scope\":\"repull\"}` (Airbnb, Booking.com, Vrbo, tiket.com and
    every other channel), or a direct, website or owner booking cancelled in Repull. For when the guest
    kept the stay after all, or the cancellation was a mistake.

    - The booking goes back to the status it had before the cancellation.
    - Its nights close again in Repull and on every connected channel (`channels` says where).
    - Channel syncs apply to it normally again: a later cancellation by the channel cancels it as usual.
    - `reservation.updated` fires with `previousAttributes.status: \"cancelled\"` and `confirmedIn:
    \"repull\"`.

    **Refused, nothing changed:**
    - `409 reservation_dates_taken` — another booking now holds some of the nights; `conflicts` lists
    them. Confirming would double-book, and there is no override.
    - `409 reservation_not_confirmable` — the booking was not cancelled in Repull: the channel cancelled
    it (`reason: cancelled_by_channel`), the channel has cancelled it too since
    (`channel_cancelled_too`), or a PMS cancelled it — restore it in the PMS (`cancelled_in_pms`). Also
    a booking that is not cancelled and not confirmed, such as a booking request (`not_cancelled`;
    answer it with accept or decline).

    Money is not re-charged: a refund made when it was cancelled stays refunded. Confirming a
    reservation that is already confirmed is not an error: the response carries `alreadyConfirmed:
    true`.

    `X-Account-Id` restricts the reservation to one connected account. Returns `403 listing_inactive`
    when the listing is inactive.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ConfirmReservationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmReservationResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,
x_account_id=x_account_id,

    )).parsed
