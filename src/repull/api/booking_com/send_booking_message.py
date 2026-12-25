from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_booking_message_body import SendBookingMessageBody
from typing import cast



def _get_kwargs(
    *,
    body: SendBookingMessageBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/booking/messaging",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SendBookingMessageBody,

) -> Response[Any | Error]:
    """ Send Booking.com message

     **Official Booking.com connection only (raw Booking.com data).** This sends through Booking.com's
    own messaging API, so it works only for properties on the official Booking.com connection. To
    message a guest on any channel and connection type, use `POST /v1/conversations/{id}/messages`. For
    a property connected through the Booking.com Extranet login it answers `422
    not_available_on_extranet` with the endpoint to use instead.

    Send a text message in a Booking.com conversation as the host. Booking enforces content rules
    similar to Airbnb.

    **Text only.** To send photos, use `POST /v1/conversations/{id}/messages` with `attachments` (JPEG
    or PNG, up to 10 MB each, with message text) — it uploads the files to Booking.com and records them
    in the conversation. Passing `attachments`, `attachment_ids` or `mediaUrl` here returns `422
    attachments_not_supported` and sends nothing.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        body (SendBookingMessageBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: SendBookingMessageBody,

) -> Any | Error | None:
    """ Send Booking.com message

     **Official Booking.com connection only (raw Booking.com data).** This sends through Booking.com's
    own messaging API, so it works only for properties on the official Booking.com connection. To
    message a guest on any channel and connection type, use `POST /v1/conversations/{id}/messages`. For
    a property connected through the Booking.com Extranet login it answers `422
    not_available_on_extranet` with the endpoint to use instead.

    Send a text message in a Booking.com conversation as the host. Booking enforces content rules
    similar to Airbnb.

    **Text only.** To send photos, use `POST /v1/conversations/{id}/messages` with `attachments` (JPEG
    or PNG, up to 10 MB each, with message text) — it uploads the files to Booking.com and records them
    in the conversation. Passing `attachments`, `attachment_ids` or `mediaUrl` here returns `422
    attachments_not_supported` and sends nothing.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        body (SendBookingMessageBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SendBookingMessageBody,

) -> Response[Any | Error]:
    """ Send Booking.com message

     **Official Booking.com connection only (raw Booking.com data).** This sends through Booking.com's
    own messaging API, so it works only for properties on the official Booking.com connection. To
    message a guest on any channel and connection type, use `POST /v1/conversations/{id}/messages`. For
    a property connected through the Booking.com Extranet login it answers `422
    not_available_on_extranet` with the endpoint to use instead.

    Send a text message in a Booking.com conversation as the host. Booking enforces content rules
    similar to Airbnb.

    **Text only.** To send photos, use `POST /v1/conversations/{id}/messages` with `attachments` (JPEG
    or PNG, up to 10 MB each, with message text) — it uploads the files to Booking.com and records them
    in the conversation. Passing `attachments`, `attachment_ids` or `mediaUrl` here returns `422
    attachments_not_supported` and sends nothing.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        body (SendBookingMessageBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: SendBookingMessageBody,

) -> Any | Error | None:
    """ Send Booking.com message

     **Official Booking.com connection only (raw Booking.com data).** This sends through Booking.com's
    own messaging API, so it works only for properties on the official Booking.com connection. To
    message a guest on any channel and connection type, use `POST /v1/conversations/{id}/messages`. For
    a property connected through the Booking.com Extranet login it answers `422
    not_available_on_extranet` with the endpoint to use instead.

    Send a text message in a Booking.com conversation as the host. Booking enforces content rules
    similar to Airbnb.

    **Text only.** To send photos, use `POST /v1/conversations/{id}/messages` with `attachments` (JPEG
    or PNG, up to 10 MB each, with message text) — it uploads the files to Booking.com and records them
    in the conversation. Passing `attachments`, `attachment_ids` or `mediaUrl` here returns `422
    attachments_not_supported` and sends nothing.

    `property_id` must be a Booking.com property connected to this workspace (`GET
    /v1/channels/booking/properties` lists them). Any other id — including one connected to a different
    workspace — returns `404 not_found`, the same answer as an id that does not exist.

    Returns `403 listing_inactive` when any listing mapped to the Booking.com property is inactive. An
    inactive listing's data is kept, but it cannot be read or changed through the API until it is
    activated. Activating it imports anything it is missing, including its calendar.

    Args:
        body (SendBookingMessageBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
