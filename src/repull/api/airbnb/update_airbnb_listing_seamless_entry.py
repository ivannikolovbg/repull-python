from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.airbnb_seamless_entry_response import AirbnbSeamlessEntryResponse
from ...models.airbnb_seamless_entry_update_request import AirbnbSeamlessEntryUpdateRequest
from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: AirbnbSeamlessEntryUpdateRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/airbnb/listings/{id}/seamless-entry".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AirbnbSeamlessEntryResponse | Any | Error | None:
    if response.status_code == 200:
        response_200 = AirbnbSeamlessEntryResponse.from_dict(response.json())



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
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AirbnbSeamlessEntryResponse | Any | Error]:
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
    body: AirbnbSeamlessEntryUpdateRequest,

) -> Response[AirbnbSeamlessEntryResponse | Any | Error]:
    """ Turn Airbnb Seamless Entry on or off, or set the backup instruction

     Change Airbnb Seamless Entry for one listing. Send at least one of:

    - `enabled`: `true` sends the lock setup and the backup entry instruction to Airbnb and reads it
    back (`status: synced`); `false` removes it on Airbnb (`status: disabled`).
    - `backupEntryInstruction`: how the guest gets in when the smart lock does not work. Airbnb requires
    one before Seamless Entry can be turned on. When Seamless Entry is on, the new instruction is sent
    to Airbnb right after.

    When both are sent, the backup instruction is saved first. Answers the listing's Seamless Entry
    state, as `GET` does.

    **Airbnb must enable it first.** Airbnb enables Seamless Entry per partner app and per host. Until
    it has, every change answers `409 seamless_entry_not_enabled` and `status` stays `not_enabled` or
    `disabled` — nothing is sent to Airbnb.

    Errors: `404 seamless_entry_no_airbnb_link` (the listing is not connected to Airbnb), `409
    seamless_entry_not_enabled` (Airbnb has not enabled Seamless Entry for this partner app and host
    yet), `409 seamless_entry_read_only_connection` (the Airbnb account is connected read-only), `422
    seamless_entry_no_lock` (no smart lock is connected to the listing), `422
    seamless_entry_backup_instruction_missing` (no backup entry instruction), `502
    seamless_entry_airbnb_failed` (Airbnb did not accept the change; retry).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-seamless-entry

    Args:
        id (int):
        body (AirbnbSeamlessEntryUpdateRequest): At least one field. When both are sent, the
            backup instruction is saved first, then Seamless Entry is turned on or off. Example:
            {'enabled': True, 'backupEntryInstruction': 'If the lock does not open, call us on the
            number in your booking and we will let you in.'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbSeamlessEntryResponse | Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbSeamlessEntryUpdateRequest,

) -> AirbnbSeamlessEntryResponse | Any | Error | None:
    """ Turn Airbnb Seamless Entry on or off, or set the backup instruction

     Change Airbnb Seamless Entry for one listing. Send at least one of:

    - `enabled`: `true` sends the lock setup and the backup entry instruction to Airbnb and reads it
    back (`status: synced`); `false` removes it on Airbnb (`status: disabled`).
    - `backupEntryInstruction`: how the guest gets in when the smart lock does not work. Airbnb requires
    one before Seamless Entry can be turned on. When Seamless Entry is on, the new instruction is sent
    to Airbnb right after.

    When both are sent, the backup instruction is saved first. Answers the listing's Seamless Entry
    state, as `GET` does.

    **Airbnb must enable it first.** Airbnb enables Seamless Entry per partner app and per host. Until
    it has, every change answers `409 seamless_entry_not_enabled` and `status` stays `not_enabled` or
    `disabled` — nothing is sent to Airbnb.

    Errors: `404 seamless_entry_no_airbnb_link` (the listing is not connected to Airbnb), `409
    seamless_entry_not_enabled` (Airbnb has not enabled Seamless Entry for this partner app and host
    yet), `409 seamless_entry_read_only_connection` (the Airbnb account is connected read-only), `422
    seamless_entry_no_lock` (no smart lock is connected to the listing), `422
    seamless_entry_backup_instruction_missing` (no backup entry instruction), `502
    seamless_entry_airbnb_failed` (Airbnb did not accept the change; retry).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-seamless-entry

    Args:
        id (int):
        body (AirbnbSeamlessEntryUpdateRequest): At least one field. When both are sent, the
            backup instruction is saved first, then Seamless Entry is turned on or off. Example:
            {'enabled': True, 'backupEntryInstruction': 'If the lock does not open, call us on the
            number in your booking and we will let you in.'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbSeamlessEntryResponse | Any | Error
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbSeamlessEntryUpdateRequest,

) -> Response[AirbnbSeamlessEntryResponse | Any | Error]:
    """ Turn Airbnb Seamless Entry on or off, or set the backup instruction

     Change Airbnb Seamless Entry for one listing. Send at least one of:

    - `enabled`: `true` sends the lock setup and the backup entry instruction to Airbnb and reads it
    back (`status: synced`); `false` removes it on Airbnb (`status: disabled`).
    - `backupEntryInstruction`: how the guest gets in when the smart lock does not work. Airbnb requires
    one before Seamless Entry can be turned on. When Seamless Entry is on, the new instruction is sent
    to Airbnb right after.

    When both are sent, the backup instruction is saved first. Answers the listing's Seamless Entry
    state, as `GET` does.

    **Airbnb must enable it first.** Airbnb enables Seamless Entry per partner app and per host. Until
    it has, every change answers `409 seamless_entry_not_enabled` and `status` stays `not_enabled` or
    `disabled` — nothing is sent to Airbnb.

    Errors: `404 seamless_entry_no_airbnb_link` (the listing is not connected to Airbnb), `409
    seamless_entry_not_enabled` (Airbnb has not enabled Seamless Entry for this partner app and host
    yet), `409 seamless_entry_read_only_connection` (the Airbnb account is connected read-only), `422
    seamless_entry_no_lock` (no smart lock is connected to the listing), `422
    seamless_entry_backup_instruction_missing` (no backup entry instruction), `502
    seamless_entry_airbnb_failed` (Airbnb did not accept the change; retry).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-seamless-entry

    Args:
        id (int):
        body (AirbnbSeamlessEntryUpdateRequest): At least one field. When both are sent, the
            backup instruction is saved first, then Seamless Entry is turned on or off. Example:
            {'enabled': True, 'backupEntryInstruction': 'If the lock does not open, call us on the
            number in your booking and we will let you in.'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbSeamlessEntryResponse | Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbSeamlessEntryUpdateRequest,

) -> AirbnbSeamlessEntryResponse | Any | Error | None:
    """ Turn Airbnb Seamless Entry on or off, or set the backup instruction

     Change Airbnb Seamless Entry for one listing. Send at least one of:

    - `enabled`: `true` sends the lock setup and the backup entry instruction to Airbnb and reads it
    back (`status: synced`); `false` removes it on Airbnb (`status: disabled`).
    - `backupEntryInstruction`: how the guest gets in when the smart lock does not work. Airbnb requires
    one before Seamless Entry can be turned on. When Seamless Entry is on, the new instruction is sent
    to Airbnb right after.

    When both are sent, the backup instruction is saved first. Answers the listing's Seamless Entry
    state, as `GET` does.

    **Airbnb must enable it first.** Airbnb enables Seamless Entry per partner app and per host. Until
    it has, every change answers `409 seamless_entry_not_enabled` and `status` stays `not_enabled` or
    `disabled` — nothing is sent to Airbnb.

    Errors: `404 seamless_entry_no_airbnb_link` (the listing is not connected to Airbnb), `409
    seamless_entry_not_enabled` (Airbnb has not enabled Seamless Entry for this partner app and host
    yet), `409 seamless_entry_read_only_connection` (the Airbnb account is connected read-only), `422
    seamless_entry_no_lock` (no smart lock is connected to the listing), `422
    seamless_entry_backup_instruction_missing` (no backup entry instruction), `502
    seamless_entry_airbnb_failed` (Airbnb did not accept the change; retry).

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Guide: https://repull.dev/docs/channels/airbnb-seamless-entry

    Args:
        id (int):
        body (AirbnbSeamlessEntryUpdateRequest): At least one field. When both are sent, the
            backup instruction is saved first, then Seamless Entry is turned on or off. Example:
            {'enabled': True, 'backupEntryInstruction': 'If the lock does not open, call us on the
            number in your booking and we will let you in.'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbSeamlessEntryResponse | Any | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
