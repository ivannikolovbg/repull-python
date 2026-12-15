from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_airbnb_property_body import UpdateAirbnbPropertyBody
from ...models.update_airbnb_property_response_200 import UpdateAirbnbPropertyResponse200
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: UpdateAirbnbPropertyBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/airbnb/properties/{id}".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateAirbnbPropertyResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateAirbnbPropertyResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateAirbnbPropertyResponse200]:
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
    body: UpdateAirbnbPropertyBody,

) -> Response[Error | UpdateAirbnbPropertyResponse200]:
    """ Update an Airbnb multi-unit property

     Partial update: only the fields you send change, and every room of the property takes the change.
    Fields: `name`, `checkIn`, `checkOut`, `instantBook`, `cancellation` (the same shapes as `PUT
    /v1/channels/airbnb/listings/{id}/booking-settings`), `houseRules`, `location`, `descriptions` and
    `spaces` (the whole list as it should be). The response carries `appliedTo.property` and the
    property read back.

    A cancellation policy the property may not use is `422 invalid_params` with `valid_values` (see
    `attributes.cancellation.eligibleShortStayPolicies`); nothing is written.

    **Room amenities are refused** (`422 room_amenity_on_property`): Airbnb stores amenities sent to a
    property as the building's. Set a room's amenities on the listing.

    **Instant Book:** a property with rooms connected through an API can stay on Instant Book even when
    you turn it off, unless the connection is allowed Request to Book by Airbnb. Repull reads it back
    and adds `instant_book_required_for_api_rooms` to `warnings` when Airbnb kept it on.

    Needs a Full access Airbnb connection.

    Args:
        id (str):
        body (UpdateAirbnbPropertyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAirbnbPropertyResponse200]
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
    body: UpdateAirbnbPropertyBody,

) -> Error | UpdateAirbnbPropertyResponse200 | None:
    """ Update an Airbnb multi-unit property

     Partial update: only the fields you send change, and every room of the property takes the change.
    Fields: `name`, `checkIn`, `checkOut`, `instantBook`, `cancellation` (the same shapes as `PUT
    /v1/channels/airbnb/listings/{id}/booking-settings`), `houseRules`, `location`, `descriptions` and
    `spaces` (the whole list as it should be). The response carries `appliedTo.property` and the
    property read back.

    A cancellation policy the property may not use is `422 invalid_params` with `valid_values` (see
    `attributes.cancellation.eligibleShortStayPolicies`); nothing is written.

    **Room amenities are refused** (`422 room_amenity_on_property`): Airbnb stores amenities sent to a
    property as the building's. Set a room's amenities on the listing.

    **Instant Book:** a property with rooms connected through an API can stay on Instant Book even when
    you turn it off, unless the connection is allowed Request to Book by Airbnb. Repull reads it back
    and adds `instant_book_required_for_api_rooms` to `warnings` when Airbnb kept it on.

    Needs a Full access Airbnb connection.

    Args:
        id (str):
        body (UpdateAirbnbPropertyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAirbnbPropertyResponse200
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
    body: UpdateAirbnbPropertyBody,

) -> Response[Error | UpdateAirbnbPropertyResponse200]:
    """ Update an Airbnb multi-unit property

     Partial update: only the fields you send change, and every room of the property takes the change.
    Fields: `name`, `checkIn`, `checkOut`, `instantBook`, `cancellation` (the same shapes as `PUT
    /v1/channels/airbnb/listings/{id}/booking-settings`), `houseRules`, `location`, `descriptions` and
    `spaces` (the whole list as it should be). The response carries `appliedTo.property` and the
    property read back.

    A cancellation policy the property may not use is `422 invalid_params` with `valid_values` (see
    `attributes.cancellation.eligibleShortStayPolicies`); nothing is written.

    **Room amenities are refused** (`422 room_amenity_on_property`): Airbnb stores amenities sent to a
    property as the building's. Set a room's amenities on the listing.

    **Instant Book:** a property with rooms connected through an API can stay on Instant Book even when
    you turn it off, unless the connection is allowed Request to Book by Airbnb. Repull reads it back
    and adds `instant_book_required_for_api_rooms` to `warnings` when Airbnb kept it on.

    Needs a Full access Airbnb connection.

    Args:
        id (str):
        body (UpdateAirbnbPropertyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAirbnbPropertyResponse200]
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
    body: UpdateAirbnbPropertyBody,

) -> Error | UpdateAirbnbPropertyResponse200 | None:
    """ Update an Airbnb multi-unit property

     Partial update: only the fields you send change, and every room of the property takes the change.
    Fields: `name`, `checkIn`, `checkOut`, `instantBook`, `cancellation` (the same shapes as `PUT
    /v1/channels/airbnb/listings/{id}/booking-settings`), `houseRules`, `location`, `descriptions` and
    `spaces` (the whole list as it should be). The response carries `appliedTo.property` and the
    property read back.

    A cancellation policy the property may not use is `422 invalid_params` with `valid_values` (see
    `attributes.cancellation.eligibleShortStayPolicies`); nothing is written.

    **Room amenities are refused** (`422 room_amenity_on_property`): Airbnb stores amenities sent to a
    property as the building's. Set a room's amenities on the listing.

    **Instant Book:** a property with rooms connected through an API can stay on Instant Book even when
    you turn it off, unless the connection is allowed Request to Book by Airbnb. Repull reads it back
    and adds `instant_book_required_for_api_rooms` to `warnings` when Airbnb kept it on.

    Needs a Full access Airbnb connection.

    Args:
        id (str):
        body (UpdateAirbnbPropertyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAirbnbPropertyResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
