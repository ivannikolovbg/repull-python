from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.webhook_event_type import WebhookEventType
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    event_type: WebhookEventType,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/webhooks/{id}/test/{event_type}".format(id=quote(str(id), safe=""),event_type=quote(str(event_type), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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
    id: UUID,
    event_type: WebhookEventType,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error]:
    r""" Send test event of a specific type

     Delivers a realistic fixture payload of the requested event type to the subscription URL. The event
    comes from a workspace the endpoint receives: your own workspace, or — for an endpoint with
    `workspaceScope: \"attached\"` that does not list your own — the first attached workspace, and then
    the envelope carries its `workspaceId` like a live event would.

    Args:
        id (UUID):
        event_type (WebhookEventType): Canonical event type identifier. Every webhook delivery
            declares one of these in its `type` field; SDKs key the discriminated `WebhookEvent` union
            on this value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
event_type=event_type,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    event_type: WebhookEventType,
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    r""" Send test event of a specific type

     Delivers a realistic fixture payload of the requested event type to the subscription URL. The event
    comes from a workspace the endpoint receives: your own workspace, or — for an endpoint with
    `workspaceScope: \"attached\"` that does not list your own — the first attached workspace, and then
    the envelope carries its `workspaceId` like a live event would.

    Args:
        id (UUID):
        event_type (WebhookEventType): Canonical event type identifier. Every webhook delivery
            declares one of these in its `type` field; SDKs key the discriminated `WebhookEvent` union
            on this value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        id=id,
event_type=event_type,
client=client,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    event_type: WebhookEventType,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error]:
    r""" Send test event of a specific type

     Delivers a realistic fixture payload of the requested event type to the subscription URL. The event
    comes from a workspace the endpoint receives: your own workspace, or — for an endpoint with
    `workspaceScope: \"attached\"` that does not list your own — the first attached workspace, and then
    the envelope carries its `workspaceId` like a live event would.

    Args:
        id (UUID):
        event_type (WebhookEventType): Canonical event type identifier. Every webhook delivery
            declares one of these in its `type` field; SDKs key the discriminated `WebhookEvent` union
            on this value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
event_type=event_type,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    event_type: WebhookEventType,
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    r""" Send test event of a specific type

     Delivers a realistic fixture payload of the requested event type to the subscription URL. The event
    comes from a workspace the endpoint receives: your own workspace, or — for an endpoint with
    `workspaceScope: \"attached\"` that does not list your own — the first attached workspace, and then
    the envelope carries its `workspaceId` like a live event would.

    Args:
        id (UUID):
        event_type (WebhookEventType): Canonical event type identifier. Every webhook delivery
            declares one of these in its `type` field; SDKs key the discriminated `WebhookEvent` union
            on this value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        id=id,
event_type=event_type,
client=client,

    )).parsed
