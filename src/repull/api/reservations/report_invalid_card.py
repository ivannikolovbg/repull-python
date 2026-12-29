from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.report_invalid_card_booking_invalid_card_report import ReportInvalidCardBookingInvalidCardReport
from ...models.report_invalid_card_expedia_invalid_card_report import ReportInvalidCardExpediaInvalidCardReport
from ...models.report_invalid_card_response_200 import ReportInvalidCardResponse200
from ...models.report_invalid_card_response_202 import ReportInvalidCardResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ReportInvalidCardBookingInvalidCardReport | ReportInvalidCardExpediaInvalidCardReport | Unset = UNSET,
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
        "url": "/v1/reservations/{id}/invalid-card".format(id=quote(str(id), safe=""),),
    }

    if not isinstance(body, Unset):
        
        if isinstance(body, ReportInvalidCardBookingInvalidCardReport):
            _kwargs["json"] = body.to_dict()
        else:
            _kwargs["json"] = body.to_dict()



    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202 | None:
    if response.status_code == 200:
        response_200 = ReportInvalidCardResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = ReportInvalidCardResponse202.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202]:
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
    body: ReportInvalidCardBookingInvalidCardReport | ReportInvalidCardExpediaInvalidCardReport | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Response[Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202]:
    r""" Report an invalid card

     Report that the guest's card is invalid (expired, wrong number, declined), or cancel the booking
    because it is. On **Booking.com** (official Booking.com connection) and **Expedia**.

    **Expedia** (Partner Central's \"Request updated card\"): send `reason` (why the card is invalid:
    `invalid_card_number`, `invalid_expiration_date`, `invalid_security_code`, `insufficient_funds`,
    `invalid_account`, `other`) and, optionally, `message` for the guest. Expedia asks the guest for a
    new card at once; it cannot be undone. Expedia decides per booking whether it takes the report (for
    example, once per booking); its refusal comes back as `422 channel_rejected` with its words.
    `cancel` is Booking.com only.

    **Booking.com**:

    - **`{}`** (or `\"cancel\": false`): Booking.com emails and texts the guest asking for a new card.
    Booking.com takes it from the booking until 00:00 on the check-in date (property time), for the
    whole reservation. `financials.cardStatus` and `reservation.card.status_changed` follow what
    Booking.com does next.
    - **`\"cancel\": true`**: Booking.com cancels the booking because the card is invalid (usually after
    the guest did not give a new one). The reservation becomes `status: cancelled` with `statusDetail:
    cancelled_invalid_card`, its nights reopen on your other channels (`released`), and
    `reservation.cancelled` fires with `cancelledIn: \"channel\"`.

    Other channels: `422 channel_not_supported`. A property connected only through the Booking.com
    Extranet login: `422 not_available_on_extranet`. `GET /v1/reservations/{id}` →
    `capabilities.canReportInvalidCard` says beforehand whether it applies.

    Send `Idempotency-Key`: a repeat with the same key replays the first response instead of reporting
    twice (a `409 idempotency_key_in_use` while the first is still running). A 5xx is not stored —
    nothing was reported — so retrying with the same key reaches the channel again.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ReportInvalidCardBookingInvalidCardReport |
            ReportInvalidCardExpediaInvalidCardReport | Unset): Booking.com and Expedia take different
            reports: send the body of the booking's channel.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202]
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
    body: ReportInvalidCardBookingInvalidCardReport | ReportInvalidCardExpediaInvalidCardReport | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202 | None:
    r""" Report an invalid card

     Report that the guest's card is invalid (expired, wrong number, declined), or cancel the booking
    because it is. On **Booking.com** (official Booking.com connection) and **Expedia**.

    **Expedia** (Partner Central's \"Request updated card\"): send `reason` (why the card is invalid:
    `invalid_card_number`, `invalid_expiration_date`, `invalid_security_code`, `insufficient_funds`,
    `invalid_account`, `other`) and, optionally, `message` for the guest. Expedia asks the guest for a
    new card at once; it cannot be undone. Expedia decides per booking whether it takes the report (for
    example, once per booking); its refusal comes back as `422 channel_rejected` with its words.
    `cancel` is Booking.com only.

    **Booking.com**:

    - **`{}`** (or `\"cancel\": false`): Booking.com emails and texts the guest asking for a new card.
    Booking.com takes it from the booking until 00:00 on the check-in date (property time), for the
    whole reservation. `financials.cardStatus` and `reservation.card.status_changed` follow what
    Booking.com does next.
    - **`\"cancel\": true`**: Booking.com cancels the booking because the card is invalid (usually after
    the guest did not give a new one). The reservation becomes `status: cancelled` with `statusDetail:
    cancelled_invalid_card`, its nights reopen on your other channels (`released`), and
    `reservation.cancelled` fires with `cancelledIn: \"channel\"`.

    Other channels: `422 channel_not_supported`. A property connected only through the Booking.com
    Extranet login: `422 not_available_on_extranet`. `GET /v1/reservations/{id}` →
    `capabilities.canReportInvalidCard` says beforehand whether it applies.

    Send `Idempotency-Key`: a repeat with the same key replays the first response instead of reporting
    twice (a `409 idempotency_key_in_use` while the first is still running). A 5xx is not stored —
    nothing was reported — so retrying with the same key reaches the channel again.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ReportInvalidCardBookingInvalidCardReport |
            ReportInvalidCardExpediaInvalidCardReport | Unset): Booking.com and Expedia take different
            reports: send the body of the booking's channel.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202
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
    body: ReportInvalidCardBookingInvalidCardReport | ReportInvalidCardExpediaInvalidCardReport | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Response[Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202]:
    r""" Report an invalid card

     Report that the guest's card is invalid (expired, wrong number, declined), or cancel the booking
    because it is. On **Booking.com** (official Booking.com connection) and **Expedia**.

    **Expedia** (Partner Central's \"Request updated card\"): send `reason` (why the card is invalid:
    `invalid_card_number`, `invalid_expiration_date`, `invalid_security_code`, `insufficient_funds`,
    `invalid_account`, `other`) and, optionally, `message` for the guest. Expedia asks the guest for a
    new card at once; it cannot be undone. Expedia decides per booking whether it takes the report (for
    example, once per booking); its refusal comes back as `422 channel_rejected` with its words.
    `cancel` is Booking.com only.

    **Booking.com**:

    - **`{}`** (or `\"cancel\": false`): Booking.com emails and texts the guest asking for a new card.
    Booking.com takes it from the booking until 00:00 on the check-in date (property time), for the
    whole reservation. `financials.cardStatus` and `reservation.card.status_changed` follow what
    Booking.com does next.
    - **`\"cancel\": true`**: Booking.com cancels the booking because the card is invalid (usually after
    the guest did not give a new one). The reservation becomes `status: cancelled` with `statusDetail:
    cancelled_invalid_card`, its nights reopen on your other channels (`released`), and
    `reservation.cancelled` fires with `cancelledIn: \"channel\"`.

    Other channels: `422 channel_not_supported`. A property connected only through the Booking.com
    Extranet login: `422 not_available_on_extranet`. `GET /v1/reservations/{id}` →
    `capabilities.canReportInvalidCard` says beforehand whether it applies.

    Send `Idempotency-Key`: a repeat with the same key replays the first response instead of reporting
    twice (a `409 idempotency_key_in_use` while the first is still running). A 5xx is not stored —
    nothing was reported — so retrying with the same key reaches the channel again.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ReportInvalidCardBookingInvalidCardReport |
            ReportInvalidCardExpediaInvalidCardReport | Unset): Booking.com and Expedia take different
            reports: send the body of the booking's channel.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202]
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
    body: ReportInvalidCardBookingInvalidCardReport | ReportInvalidCardExpediaInvalidCardReport | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202 | None:
    r""" Report an invalid card

     Report that the guest's card is invalid (expired, wrong number, declined), or cancel the booking
    because it is. On **Booking.com** (official Booking.com connection) and **Expedia**.

    **Expedia** (Partner Central's \"Request updated card\"): send `reason` (why the card is invalid:
    `invalid_card_number`, `invalid_expiration_date`, `invalid_security_code`, `insufficient_funds`,
    `invalid_account`, `other`) and, optionally, `message` for the guest. Expedia asks the guest for a
    new card at once; it cannot be undone. Expedia decides per booking whether it takes the report (for
    example, once per booking); its refusal comes back as `422 channel_rejected` with its words.
    `cancel` is Booking.com only.

    **Booking.com**:

    - **`{}`** (or `\"cancel\": false`): Booking.com emails and texts the guest asking for a new card.
    Booking.com takes it from the booking until 00:00 on the check-in date (property time), for the
    whole reservation. `financials.cardStatus` and `reservation.card.status_changed` follow what
    Booking.com does next.
    - **`\"cancel\": true`**: Booking.com cancels the booking because the card is invalid (usually after
    the guest did not give a new one). The reservation becomes `status: cancelled` with `statusDetail:
    cancelled_invalid_card`, its nights reopen on your other channels (`released`), and
    `reservation.cancelled` fires with `cancelledIn: \"channel\"`.

    Other channels: `422 channel_not_supported`. A property connected only through the Booking.com
    Extranet login: `422 not_available_on_extranet`. `GET /v1/reservations/{id}` →
    `capabilities.canReportInvalidCard` says beforehand whether it applies.

    Send `Idempotency-Key`: a repeat with the same key replays the first response instead of reporting
    twice (a `409 idempotency_key_in_use` while the first is still running). A 5xx is not stored —
    nothing was reported — so retrying with the same key reaches the channel again.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ReportInvalidCardBookingInvalidCardReport |
            ReportInvalidCardExpediaInvalidCardReport | Unset): Booking.com and Expedia take different
            reports: send the body of the booking's channel.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReportInvalidCardResponse200 | ReportInvalidCardResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,
x_account_id=x_account_id,

    )).parsed
