from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_expedia_reservation_response_200 import GetExpediaReservationResponse200
from ...models.get_expedia_reservation_response_202 import GetExpediaReservationResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    code: str,
    *,
    options: str | Unset = UNSET,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["options"] = options

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/expedia/reservations/{code}".format(code=quote(str(code), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202 | None:
    if response.status_code == 200:
        response_200 = GetExpediaReservationResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = GetExpediaReservationResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    code: str,
    *,
    client: AuthenticatedClient | Client,
    options: str | Unset = UNSET,
    wait: bool | Unset = UNSET,

) -> Response[Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202]:
    """ Read an Expedia booking

     Re-reads the booking in Partner Central (guests, rate plan, amounts — guest total, Expedia's share,
    payout, taxes — payment lines, virtual card window, arrival time, requests, what Partner Central
    allows next) and applies it to the reservation. `?options=<action>`: Partner Central's pre-read for
    no_show, mark_cancelled, remove_nights, refund, charge, cancel_payment or resend_payment_request
    (original amount, reasons, refund limit) or why it refuses now.

    Args:
        code (str):
        options (str | Unset):
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202]
     """


    kwargs = _get_kwargs(
        code=code,
options=options,
wait=wait,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    code: str,
    *,
    client: AuthenticatedClient | Client,
    options: str | Unset = UNSET,
    wait: bool | Unset = UNSET,

) -> Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202 | None:
    """ Read an Expedia booking

     Re-reads the booking in Partner Central (guests, rate plan, amounts — guest total, Expedia's share,
    payout, taxes — payment lines, virtual card window, arrival time, requests, what Partner Central
    allows next) and applies it to the reservation. `?options=<action>`: Partner Central's pre-read for
    no_show, mark_cancelled, remove_nights, refund, charge, cancel_payment or resend_payment_request
    (original amount, reasons, refund limit) or why it refuses now.

    Args:
        code (str):
        options (str | Unset):
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202
     """


    return sync_detailed(
        code=code,
client=client,
options=options,
wait=wait,

    ).parsed

async def asyncio_detailed(
    code: str,
    *,
    client: AuthenticatedClient | Client,
    options: str | Unset = UNSET,
    wait: bool | Unset = UNSET,

) -> Response[Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202]:
    """ Read an Expedia booking

     Re-reads the booking in Partner Central (guests, rate plan, amounts — guest total, Expedia's share,
    payout, taxes — payment lines, virtual card window, arrival time, requests, what Partner Central
    allows next) and applies it to the reservation. `?options=<action>`: Partner Central's pre-read for
    no_show, mark_cancelled, remove_nights, refund, charge, cancel_payment or resend_payment_request
    (original amount, reasons, refund limit) or why it refuses now.

    Args:
        code (str):
        options (str | Unset):
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202]
     """


    kwargs = _get_kwargs(
        code=code,
options=options,
wait=wait,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    code: str,
    *,
    client: AuthenticatedClient | Client,
    options: str | Unset = UNSET,
    wait: bool | Unset = UNSET,

) -> Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202 | None:
    """ Read an Expedia booking

     Re-reads the booking in Partner Central (guests, rate plan, amounts — guest total, Expedia's share,
    payout, taxes — payment lines, virtual card window, arrival time, requests, what Partner Central
    allows next) and applies it to the reservation. `?options=<action>`: Partner Central's pre-read for
    no_show, mark_cancelled, remove_nights, refund, charge, cancel_payment or resend_payment_request
    (original amount, reasons, refund limit) or why it refuses now.

    Args:
        code (str):
        options (str | Unset):
        wait (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExpediaReservationResponse200 | GetExpediaReservationResponse202
     """


    return (await asyncio_detailed(
        code=code,
client=client,
options=options,
wait=wait,

    )).parsed
