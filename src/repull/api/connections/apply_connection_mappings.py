from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.apply_connection_mappings_body import ApplyConnectionMappingsBody
from ...models.apply_connection_mappings_response_200 import ApplyConnectionMappingsResponse200
from ...models.error import Error
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: ApplyConnectionMappingsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/connections/{id}/mappings".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ApplyConnectionMappingsResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = ApplyConnectionMappingsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ApplyConnectionMappingsResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyConnectionMappingsBody,

) -> Response[ApplyConnectionMappingsResponse200 | Error]:
    """ Map, unmap or create listings for units

     One instruction per unit: `{unitId, listingId}` maps, `{unitId, listingId: null}` unmaps, `{unitId,
    create: true}` creates a listing. Answers per unit.

    Mapping a unit to another listing moves the unit's existing reservations (past, upcoming and
    cancelled), their conversations and reviews to that listing, and new bookings land there; the old
    listing is kept as it is. Unmapping a unit leaves its existing reservations where they are.

    Vrbo: nothing is imported when the account is signed in. Applying a mapping that maps at least one
    unit starts the import: upcoming bookings and the last 30 days of messages first, then the whole
    account history. Follow it on `GET /v1/connect/vrbo-login` (`accounts[].import`).

    Auth: a Repull API key, or a Connect session token (`sessionId`) while the hosted flow is mapping.

    Args:
        id (str):
        body (ApplyConnectionMappingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplyConnectionMappingsResponse200 | Error]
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
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyConnectionMappingsBody,

) -> ApplyConnectionMappingsResponse200 | Error | None:
    """ Map, unmap or create listings for units

     One instruction per unit: `{unitId, listingId}` maps, `{unitId, listingId: null}` unmaps, `{unitId,
    create: true}` creates a listing. Answers per unit.

    Mapping a unit to another listing moves the unit's existing reservations (past, upcoming and
    cancelled), their conversations and reviews to that listing, and new bookings land there; the old
    listing is kept as it is. Unmapping a unit leaves its existing reservations where they are.

    Vrbo: nothing is imported when the account is signed in. Applying a mapping that maps at least one
    unit starts the import: upcoming bookings and the last 30 days of messages first, then the whole
    account history. Follow it on `GET /v1/connect/vrbo-login` (`accounts[].import`).

    Auth: a Repull API key, or a Connect session token (`sessionId`) while the hosted flow is mapping.

    Args:
        id (str):
        body (ApplyConnectionMappingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplyConnectionMappingsResponse200 | Error
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyConnectionMappingsBody,

) -> Response[ApplyConnectionMappingsResponse200 | Error]:
    """ Map, unmap or create listings for units

     One instruction per unit: `{unitId, listingId}` maps, `{unitId, listingId: null}` unmaps, `{unitId,
    create: true}` creates a listing. Answers per unit.

    Mapping a unit to another listing moves the unit's existing reservations (past, upcoming and
    cancelled), their conversations and reviews to that listing, and new bookings land there; the old
    listing is kept as it is. Unmapping a unit leaves its existing reservations where they are.

    Vrbo: nothing is imported when the account is signed in. Applying a mapping that maps at least one
    unit starts the import: upcoming bookings and the last 30 days of messages first, then the whole
    account history. Follow it on `GET /v1/connect/vrbo-login` (`accounts[].import`).

    Auth: a Repull API key, or a Connect session token (`sessionId`) while the hosted flow is mapping.

    Args:
        id (str):
        body (ApplyConnectionMappingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplyConnectionMappingsResponse200 | Error]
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
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyConnectionMappingsBody,

) -> ApplyConnectionMappingsResponse200 | Error | None:
    """ Map, unmap or create listings for units

     One instruction per unit: `{unitId, listingId}` maps, `{unitId, listingId: null}` unmaps, `{unitId,
    create: true}` creates a listing. Answers per unit.

    Mapping a unit to another listing moves the unit's existing reservations (past, upcoming and
    cancelled), their conversations and reviews to that listing, and new bookings land there; the old
    listing is kept as it is. Unmapping a unit leaves its existing reservations where they are.

    Vrbo: nothing is imported when the account is signed in. Applying a mapping that maps at least one
    unit starts the import: upcoming bookings and the last 30 days of messages first, then the whole
    account history. Follow it on `GET /v1/connect/vrbo-login` (`accounts[].import`).

    Auth: a Repull API key, or a Connect session token (`sessionId`) while the hosted flow is mapping.

    Args:
        id (str):
        body (ApplyConnectionMappingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplyConnectionMappingsResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
