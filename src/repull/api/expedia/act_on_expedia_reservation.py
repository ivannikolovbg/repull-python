from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.act_on_expedia_reservation_body import ActOnExpediaReservationBody
from ...models.act_on_expedia_reservation_response_200 import ActOnExpediaReservationResponse200
from ...models.act_on_expedia_reservation_response_202 import ActOnExpediaReservationResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    code: str,
    *,
    body: ActOnExpediaReservationBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/expedia/reservations/{code}".format(code=quote(str(code), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error | None:
    if response.status_code == 200:
        response_200 = ActOnExpediaReservationResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = ActOnExpediaReservationResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error]:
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
    body: ActOnExpediaReservationBody,
    wait: bool | Unset = UNSET,

) -> Response[ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error]:
    """ Act on an Expedia booking

     `action`: accept / decline (booking requests), cancel (`reason`: guestRequested | propertyClosure),
    confirm (`confirmation_code`: the property's own number) — these change the booking at once and
    Expedia notifies the guest, so they take no `preview` — and no_show, mark_cancelled, refund
    (`amount`, `reason`), charge (`amount`), cancel_payment / resend_payment_request (`payment_id`),
    vr_cancel (`refund_level`), which Partner Central allows from check-in day and previews with
    `preview: true`.

    Args:
        code (str):
        wait (bool | Unset):
        body (ActOnExpediaReservationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error]
     """


    kwargs = _get_kwargs(
        code=code,
body=body,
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
    body: ActOnExpediaReservationBody,
    wait: bool | Unset = UNSET,

) -> ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error | None:
    """ Act on an Expedia booking

     `action`: accept / decline (booking requests), cancel (`reason`: guestRequested | propertyClosure),
    confirm (`confirmation_code`: the property's own number) — these change the booking at once and
    Expedia notifies the guest, so they take no `preview` — and no_show, mark_cancelled, refund
    (`amount`, `reason`), charge (`amount`), cancel_payment / resend_payment_request (`payment_id`),
    vr_cancel (`refund_level`), which Partner Central allows from check-in day and previews with
    `preview: true`.

    Args:
        code (str):
        wait (bool | Unset):
        body (ActOnExpediaReservationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error
     """


    return sync_detailed(
        code=code,
client=client,
body=body,
wait=wait,

    ).parsed

async def asyncio_detailed(
    code: str,
    *,
    client: AuthenticatedClient | Client,
    body: ActOnExpediaReservationBody,
    wait: bool | Unset = UNSET,

) -> Response[ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error]:
    """ Act on an Expedia booking

     `action`: accept / decline (booking requests), cancel (`reason`: guestRequested | propertyClosure),
    confirm (`confirmation_code`: the property's own number) — these change the booking at once and
    Expedia notifies the guest, so they take no `preview` — and no_show, mark_cancelled, refund
    (`amount`, `reason`), charge (`amount`), cancel_payment / resend_payment_request (`payment_id`),
    vr_cancel (`refund_level`), which Partner Central allows from check-in day and previews with
    `preview: true`.

    Args:
        code (str):
        wait (bool | Unset):
        body (ActOnExpediaReservationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error]
     """


    kwargs = _get_kwargs(
        code=code,
body=body,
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
    body: ActOnExpediaReservationBody,
    wait: bool | Unset = UNSET,

) -> ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error | None:
    """ Act on an Expedia booking

     `action`: accept / decline (booking requests), cancel (`reason`: guestRequested | propertyClosure),
    confirm (`confirmation_code`: the property's own number) — these change the booking at once and
    Expedia notifies the guest, so they take no `preview` — and no_show, mark_cancelled, refund
    (`amount`, `reason`), charge (`amount`), cancel_payment / resend_payment_request (`payment_id`),
    vr_cancel (`refund_level`), which Partner Central allows from check-in day and previews with
    `preview: true`.

    Args:
        code (str):
        wait (bool | Unset):
        body (ActOnExpediaReservationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActOnExpediaReservationResponse200 | ActOnExpediaReservationResponse202 | Error
     """


    return (await asyncio_detailed(
        code=code,
client=client,
body=body,
wait=wait,

    )).parsed
