from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.report_no_show_body import ReportNoShowBody
from ...models.report_no_show_response_200 import ReportNoShowResponse200
from ...models.report_no_show_response_202 import ReportNoShowResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ReportNoShowBody | Unset = UNSET,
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
        "url": "/v1/reservations/{id}/no-show".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ReportNoShowResponse200 | ReportNoShowResponse202 | None:
    if response.status_code == 200:
        response_200 = ReportNoShowResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = ReportNoShowResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ReportNoShowResponse200 | ReportNoShowResponse202]:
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
    body: ReportNoShowBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Response[Error | ReportNoShowResponse200 | ReportNoShowResponse202]:
    r""" Report a no-show

     Report that the guest did not show up.

    **Booking.com** (official Booking.com connection): sent to Booking.com as a no-show, for the whole
    reservation or for some of its rooms (`rooms`), optionally waiving the no-show fee (`waiveFees` —
    Booking.com then charges no commission for the booking). Booking.com takes it from 00:00 on the
    check-in date (property time) until 48 hours after the check-out date. **A no-show is final:**
    Booking.com releases the room and the booking cannot change any more, so the reservation becomes
    `status: cancelled` with `statusDetail: no_show`, its nights reopen on your other channels
    (`released`), and `reservation.cancelled` fires with `cancelledIn: \"channel\"`.

    **Expedia**: Partner Central's no-show, the same as `POST /v1/channels/expedia/reservations/{code}`
    with `{\"action\":\"no_show\"}` (from check-in day). Send no body. While Partner Central is still
    working the answer is `202` with a `jobId` to read at `GET /v1/channels/expedia/jobs/{jobId}`.

    Other channels: `422 channel_not_supported`. A property connected only through the Booking.com
    Extranet login: `422 not_available_on_extranet`. `GET /v1/reservations/{id}` →
    `capabilities.canReportNoShow` says beforehand whether it applies, and
    `capabilities.windows.canReportNoShow` when.

    Send `Idempotency-Key`: a repeat with the same key replays the first response instead of reporting
    twice (a `409 idempotency_key_in_use` while the first is still running). A 5xx is not stored —
    nothing was reported — so retrying with the same key reaches the channel again.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ReportNoShowBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReportNoShowResponse200 | ReportNoShowResponse202]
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
    body: ReportNoShowBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Error | ReportNoShowResponse200 | ReportNoShowResponse202 | None:
    r""" Report a no-show

     Report that the guest did not show up.

    **Booking.com** (official Booking.com connection): sent to Booking.com as a no-show, for the whole
    reservation or for some of its rooms (`rooms`), optionally waiving the no-show fee (`waiveFees` —
    Booking.com then charges no commission for the booking). Booking.com takes it from 00:00 on the
    check-in date (property time) until 48 hours after the check-out date. **A no-show is final:**
    Booking.com releases the room and the booking cannot change any more, so the reservation becomes
    `status: cancelled` with `statusDetail: no_show`, its nights reopen on your other channels
    (`released`), and `reservation.cancelled` fires with `cancelledIn: \"channel\"`.

    **Expedia**: Partner Central's no-show, the same as `POST /v1/channels/expedia/reservations/{code}`
    with `{\"action\":\"no_show\"}` (from check-in day). Send no body. While Partner Central is still
    working the answer is `202` with a `jobId` to read at `GET /v1/channels/expedia/jobs/{jobId}`.

    Other channels: `422 channel_not_supported`. A property connected only through the Booking.com
    Extranet login: `422 not_available_on_extranet`. `GET /v1/reservations/{id}` →
    `capabilities.canReportNoShow` says beforehand whether it applies, and
    `capabilities.windows.canReportNoShow` when.

    Send `Idempotency-Key`: a repeat with the same key replays the first response instead of reporting
    twice (a `409 idempotency_key_in_use` while the first is still running). A 5xx is not stored —
    nothing was reported — so retrying with the same key reaches the channel again.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ReportNoShowBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReportNoShowResponse200 | ReportNoShowResponse202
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
    body: ReportNoShowBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Response[Error | ReportNoShowResponse200 | ReportNoShowResponse202]:
    r""" Report a no-show

     Report that the guest did not show up.

    **Booking.com** (official Booking.com connection): sent to Booking.com as a no-show, for the whole
    reservation or for some of its rooms (`rooms`), optionally waiving the no-show fee (`waiveFees` —
    Booking.com then charges no commission for the booking). Booking.com takes it from 00:00 on the
    check-in date (property time) until 48 hours after the check-out date. **A no-show is final:**
    Booking.com releases the room and the booking cannot change any more, so the reservation becomes
    `status: cancelled` with `statusDetail: no_show`, its nights reopen on your other channels
    (`released`), and `reservation.cancelled` fires with `cancelledIn: \"channel\"`.

    **Expedia**: Partner Central's no-show, the same as `POST /v1/channels/expedia/reservations/{code}`
    with `{\"action\":\"no_show\"}` (from check-in day). Send no body. While Partner Central is still
    working the answer is `202` with a `jobId` to read at `GET /v1/channels/expedia/jobs/{jobId}`.

    Other channels: `422 channel_not_supported`. A property connected only through the Booking.com
    Extranet login: `422 not_available_on_extranet`. `GET /v1/reservations/{id}` →
    `capabilities.canReportNoShow` says beforehand whether it applies, and
    `capabilities.windows.canReportNoShow` when.

    Send `Idempotency-Key`: a repeat with the same key replays the first response instead of reporting
    twice (a `409 idempotency_key_in_use` while the first is still running). A 5xx is not stored —
    nothing was reported — so retrying with the same key reaches the channel again.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ReportNoShowBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReportNoShowResponse200 | ReportNoShowResponse202]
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
    body: ReportNoShowBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    x_account_id: str | Unset = UNSET,

) -> Error | ReportNoShowResponse200 | ReportNoShowResponse202 | None:
    r""" Report a no-show

     Report that the guest did not show up.

    **Booking.com** (official Booking.com connection): sent to Booking.com as a no-show, for the whole
    reservation or for some of its rooms (`rooms`), optionally waiving the no-show fee (`waiveFees` —
    Booking.com then charges no commission for the booking). Booking.com takes it from 00:00 on the
    check-in date (property time) until 48 hours after the check-out date. **A no-show is final:**
    Booking.com releases the room and the booking cannot change any more, so the reservation becomes
    `status: cancelled` with `statusDetail: no_show`, its nights reopen on your other channels
    (`released`), and `reservation.cancelled` fires with `cancelledIn: \"channel\"`.

    **Expedia**: Partner Central's no-show, the same as `POST /v1/channels/expedia/reservations/{code}`
    with `{\"action\":\"no_show\"}` (from check-in day). Send no body. While Partner Central is still
    working the answer is `202` with a `jobId` to read at `GET /v1/channels/expedia/jobs/{jobId}`.

    Other channels: `422 channel_not_supported`. A property connected only through the Booking.com
    Extranet login: `422 not_available_on_extranet`. `GET /v1/reservations/{id}` →
    `capabilities.canReportNoShow` says beforehand whether it applies, and
    `capabilities.windows.canReportNoShow` when.

    Send `Idempotency-Key`: a repeat with the same key replays the first response instead of reporting
    twice (a `409 idempotency_key_in_use` while the first is still running). A 5xx is not stored —
    nothing was reported — so retrying with the same key reaches the channel again.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        x_account_id (str | Unset):  Example: 126.
        body (ReportNoShowBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReportNoShowResponse200 | ReportNoShowResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,
x_account_id=x_account_id,

    )).parsed
