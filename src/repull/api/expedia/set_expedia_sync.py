from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.set_expedia_sync_body import SetExpediaSyncBody
from ...models.set_expedia_sync_response_200 import SetExpediaSyncResponse200
from typing import cast



def _get_kwargs(
    property_id: str,
    *,
    body: SetExpediaSyncBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/expedia/properties/{property_id}/sync".format(property_id=quote(str(property_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SetExpediaSyncResponse200 | None:
    if response.status_code == 200:
        response_200 = SetExpediaSyncResponse200.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SetExpediaSyncResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaSyncBody,

) -> Response[SetExpediaSyncResponse200]:
    """ Turn Expedia rates & availability sync on or off

     On: the mapped listings' calendars (500 days) are pushed to Expedia, then kept in step as they
    change. Units for sale each night = mapped listings free that night; the rate is the room type's
    rate-source listing's price, or the lowest free unit's. Bookings come back as reservations on the
    unit they were assigned to.

    Args:
        property_id (str):
        body (SetExpediaSyncBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SetExpediaSyncResponse200]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaSyncBody,

) -> SetExpediaSyncResponse200 | None:
    """ Turn Expedia rates & availability sync on or off

     On: the mapped listings' calendars (500 days) are pushed to Expedia, then kept in step as they
    change. Units for sale each night = mapped listings free that night; the rate is the room type's
    rate-source listing's price, or the lowest free unit's. Bookings come back as reservations on the
    unit they were assigned to.

    Args:
        property_id (str):
        body (SetExpediaSyncBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SetExpediaSyncResponse200
     """


    return sync_detailed(
        property_id=property_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaSyncBody,

) -> Response[SetExpediaSyncResponse200]:
    """ Turn Expedia rates & availability sync on or off

     On: the mapped listings' calendars (500 days) are pushed to Expedia, then kept in step as they
    change. Units for sale each night = mapped listings free that night; the rate is the room type's
    rate-source listing's price, or the lowest free unit's. Bookings come back as reservations on the
    unit they were assigned to.

    Args:
        property_id (str):
        body (SetExpediaSyncBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SetExpediaSyncResponse200]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    property_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetExpediaSyncBody,

) -> SetExpediaSyncResponse200 | None:
    """ Turn Expedia rates & availability sync on or off

     On: the mapped listings' calendars (500 days) are pushed to Expedia, then kept in step as they
    change. Units for sale each night = mapped listings free that night; the rate is the room type's
    rate-source listing's price, or the lowest free unit's. Bookings come back as reservations on the
    unit they were assigned to.

    Args:
        property_id (str):
        body (SetExpediaSyncBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SetExpediaSyncResponse200
     """


    return (await asyncio_detailed(
        property_id=property_id,
client=client,
body=body,

    )).parsed
