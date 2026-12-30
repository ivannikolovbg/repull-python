from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_workspace_settings_body import UpdateWorkspaceSettingsBody
from ...models.update_workspace_settings_response_200 import UpdateWorkspaceSettingsResponse200
from typing import cast



def _get_kwargs(
    *,
    body: UpdateWorkspaceSettingsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/workspace/settings",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateWorkspaceSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateWorkspaceSettingsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())



        return response_402

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateWorkspaceSettingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateWorkspaceSettingsBody,

) -> Response[Error | UpdateWorkspaceSettingsResponse200]:
    r""" Update workspace settings

     Turn the card vault on or off, or set how long cards are kept after check-out.

    `{ \"cardVault\": { \"enabled\": true } }` turns it on: every card that arrives on this workspace's
    (and its sub-workspaces') reservations from then on is tokenized, and the stored cards for current
    and future stays are tokenized at once (`tokenizedNow`; `GET` shows `cardsToTokenize` beforehand).
    **$0.03 per tokenized card**, once, on the monthly Repull invoice; reveals and deletes are free. It
    needs a paid Repull plan (`409 plan_required`) with a saved payment method (`409
    payment_method_required`); nothing is created or billed when refused. `{ \"cardVault\": {
    \"enabled\": false } }` stops new tokens and charges; existing tokens stay and can still be deleted.
    `deleteAfterDays`: days after check-out before a card is deleted automatically (default 30, `null` =
    keep). Set on the parent workspace: a sub-workspace answers `403 forbidden`.

    Args:
        body (UpdateWorkspaceSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateWorkspaceSettingsResponse200]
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
    body: UpdateWorkspaceSettingsBody,

) -> Error | UpdateWorkspaceSettingsResponse200 | None:
    r""" Update workspace settings

     Turn the card vault on or off, or set how long cards are kept after check-out.

    `{ \"cardVault\": { \"enabled\": true } }` turns it on: every card that arrives on this workspace's
    (and its sub-workspaces') reservations from then on is tokenized, and the stored cards for current
    and future stays are tokenized at once (`tokenizedNow`; `GET` shows `cardsToTokenize` beforehand).
    **$0.03 per tokenized card**, once, on the monthly Repull invoice; reveals and deletes are free. It
    needs a paid Repull plan (`409 plan_required`) with a saved payment method (`409
    payment_method_required`); nothing is created or billed when refused. `{ \"cardVault\": {
    \"enabled\": false } }` stops new tokens and charges; existing tokens stay and can still be deleted.
    `deleteAfterDays`: days after check-out before a card is deleted automatically (default 30, `null` =
    keep). Set on the parent workspace: a sub-workspace answers `403 forbidden`.

    Args:
        body (UpdateWorkspaceSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateWorkspaceSettingsResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateWorkspaceSettingsBody,

) -> Response[Error | UpdateWorkspaceSettingsResponse200]:
    r""" Update workspace settings

     Turn the card vault on or off, or set how long cards are kept after check-out.

    `{ \"cardVault\": { \"enabled\": true } }` turns it on: every card that arrives on this workspace's
    (and its sub-workspaces') reservations from then on is tokenized, and the stored cards for current
    and future stays are tokenized at once (`tokenizedNow`; `GET` shows `cardsToTokenize` beforehand).
    **$0.03 per tokenized card**, once, on the monthly Repull invoice; reveals and deletes are free. It
    needs a paid Repull plan (`409 plan_required`) with a saved payment method (`409
    payment_method_required`); nothing is created or billed when refused. `{ \"cardVault\": {
    \"enabled\": false } }` stops new tokens and charges; existing tokens stay and can still be deleted.
    `deleteAfterDays`: days after check-out before a card is deleted automatically (default 30, `null` =
    keep). Set on the parent workspace: a sub-workspace answers `403 forbidden`.

    Args:
        body (UpdateWorkspaceSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateWorkspaceSettingsResponse200]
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
    body: UpdateWorkspaceSettingsBody,

) -> Error | UpdateWorkspaceSettingsResponse200 | None:
    r""" Update workspace settings

     Turn the card vault on or off, or set how long cards are kept after check-out.

    `{ \"cardVault\": { \"enabled\": true } }` turns it on: every card that arrives on this workspace's
    (and its sub-workspaces') reservations from then on is tokenized, and the stored cards for current
    and future stays are tokenized at once (`tokenizedNow`; `GET` shows `cardsToTokenize` beforehand).
    **$0.03 per tokenized card**, once, on the monthly Repull invoice; reveals and deletes are free. It
    needs a paid Repull plan (`409 plan_required`) with a saved payment method (`409
    payment_method_required`); nothing is created or billed when refused. `{ \"cardVault\": {
    \"enabled\": false } }` stops new tokens and charges; existing tokens stay and can still be deleted.
    `deleteAfterDays`: days after check-out before a card is deleted automatically (default 30, `null` =
    keep). Set on the parent workspace: a sub-workspace answers `403 forbidden`.

    Args:
        body (UpdateWorkspaceSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateWorkspaceSettingsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
