from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_expedia_reservation_access_instructions_body import SetExpediaReservationAccessInstructionsBody
from ...models.set_expedia_reservation_access_instructions_response_200 import SetExpediaReservationAccessInstructionsResponse200
from ...models.set_expedia_reservation_access_instructions_response_202 import SetExpediaReservationAccessInstructionsResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    code: str,
    *,
    body: SetExpediaReservationAccessInstructionsBody,
    wait: bool | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["wait"] = wait


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/expedia/reservations/{code}/access-instructions".format(code=quote(str(code), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202 | None:
    if response.status_code == 200:
        response_200 = SetExpediaReservationAccessInstructionsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = SetExpediaReservationAccessInstructionsResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202]:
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
    body: SetExpediaReservationAccessInstructionsBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202]:
    """ Set the arrival instructions

     Sets and reads back the booking's access instructions (`supported: false` on Expedia-model
    bookings).

    Args:
        code (str):
        wait (bool | Unset):
        body (SetExpediaReservationAccessInstructionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202]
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
    body: SetExpediaReservationAccessInstructionsBody,
    wait: bool | Unset = UNSET,

) -> Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202 | None:
    """ Set the arrival instructions

     Sets and reads back the booking's access instructions (`supported: false` on Expedia-model
    bookings).

    Args:
        code (str):
        wait (bool | Unset):
        body (SetExpediaReservationAccessInstructionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202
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
    body: SetExpediaReservationAccessInstructionsBody,
    wait: bool | Unset = UNSET,

) -> Response[Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202]:
    """ Set the arrival instructions

     Sets and reads back the booking's access instructions (`supported: false` on Expedia-model
    bookings).

    Args:
        code (str):
        wait (bool | Unset):
        body (SetExpediaReservationAccessInstructionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202]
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
    body: SetExpediaReservationAccessInstructionsBody,
    wait: bool | Unset = UNSET,

) -> Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202 | None:
    """ Set the arrival instructions

     Sets and reads back the booking's access instructions (`supported: false` on Expedia-model
    bookings).

    Args:
        code (str):
        wait (bool | Unset):
        body (SetExpediaReservationAccessInstructionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetExpediaReservationAccessInstructionsResponse200 | SetExpediaReservationAccessInstructionsResponse202
     """


    return (await asyncio_detailed(
        code=code,
client=client,
body=body,
wait=wait,

    )).parsed
