from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_length_of_stay_prices_body import SetLengthOfStayPricesBody
from ...models.set_length_of_stay_prices_response_200 import SetLengthOfStayPricesResponse200
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: SetLengthOfStayPricesBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/listings/{id}/pricing/length-of-stay/prices".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SetLengthOfStayPricesResponse200 | None:
    if response.status_code == 200:
        response_200 = SetLengthOfStayPricesResponse200.from_dict(response.json())



        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SetLengthOfStayPricesResponse200]:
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
    body: SetLengthOfStayPricesBody,

) -> Response[Error | SetLengthOfStayPricesResponse200]:
    r""" Set length-of-stay prices (beta)

     Whole-stay prices per check-in date and number of nights, for listings a channel prices by length of
    stay:

    - **Booking.com**: room-rates already on length-of-stay pricing. Booking.com switches a room-rate to
    it (through its Connectivity Support; this clears the room-rate's prices). Repull never switches it.
    Without `ratePlanId`, every length-of-stay room-rate of the listing's room is written.
    - **Airbnb**: listings on Airbnb's length-of-stay records.
    - **Vrbo** has no length-of-stay prices (`422 los_prices_not_supported`).

    Every targeted channel is checked first; a refusal sends nothing. Neither channel can read these
    prices back, so a write the channel accepted is reported as `applied: \"unverified\"`; `GET` on this
    path returns Repull’s copy of what it sent, with `sentAt`.

    Beta: enabled per workspace (`403 feature_not_enabled` otherwise). For discounts on every channel,
    use `PUT /v1/listings/{id}/pricing/length-of-stay`.

    Args:
        id (int):
        body (SetLengthOfStayPricesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetLengthOfStayPricesResponse200]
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
    body: SetLengthOfStayPricesBody,

) -> Error | SetLengthOfStayPricesResponse200 | None:
    r""" Set length-of-stay prices (beta)

     Whole-stay prices per check-in date and number of nights, for listings a channel prices by length of
    stay:

    - **Booking.com**: room-rates already on length-of-stay pricing. Booking.com switches a room-rate to
    it (through its Connectivity Support; this clears the room-rate's prices). Repull never switches it.
    Without `ratePlanId`, every length-of-stay room-rate of the listing's room is written.
    - **Airbnb**: listings on Airbnb's length-of-stay records.
    - **Vrbo** has no length-of-stay prices (`422 los_prices_not_supported`).

    Every targeted channel is checked first; a refusal sends nothing. Neither channel can read these
    prices back, so a write the channel accepted is reported as `applied: \"unverified\"`; `GET` on this
    path returns Repull’s copy of what it sent, with `sentAt`.

    Beta: enabled per workspace (`403 feature_not_enabled` otherwise). For discounts on every channel,
    use `PUT /v1/listings/{id}/pricing/length-of-stay`.

    Args:
        id (int):
        body (SetLengthOfStayPricesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetLengthOfStayPricesResponse200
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
    body: SetLengthOfStayPricesBody,

) -> Response[Error | SetLengthOfStayPricesResponse200]:
    r""" Set length-of-stay prices (beta)

     Whole-stay prices per check-in date and number of nights, for listings a channel prices by length of
    stay:

    - **Booking.com**: room-rates already on length-of-stay pricing. Booking.com switches a room-rate to
    it (through its Connectivity Support; this clears the room-rate's prices). Repull never switches it.
    Without `ratePlanId`, every length-of-stay room-rate of the listing's room is written.
    - **Airbnb**: listings on Airbnb's length-of-stay records.
    - **Vrbo** has no length-of-stay prices (`422 los_prices_not_supported`).

    Every targeted channel is checked first; a refusal sends nothing. Neither channel can read these
    prices back, so a write the channel accepted is reported as `applied: \"unverified\"`; `GET` on this
    path returns Repull’s copy of what it sent, with `sentAt`.

    Beta: enabled per workspace (`403 feature_not_enabled` otherwise). For discounts on every channel,
    use `PUT /v1/listings/{id}/pricing/length-of-stay`.

    Args:
        id (int):
        body (SetLengthOfStayPricesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetLengthOfStayPricesResponse200]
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
    body: SetLengthOfStayPricesBody,

) -> Error | SetLengthOfStayPricesResponse200 | None:
    r""" Set length-of-stay prices (beta)

     Whole-stay prices per check-in date and number of nights, for listings a channel prices by length of
    stay:

    - **Booking.com**: room-rates already on length-of-stay pricing. Booking.com switches a room-rate to
    it (through its Connectivity Support; this clears the room-rate's prices). Repull never switches it.
    Without `ratePlanId`, every length-of-stay room-rate of the listing's room is written.
    - **Airbnb**: listings on Airbnb's length-of-stay records.
    - **Vrbo** has no length-of-stay prices (`422 los_prices_not_supported`).

    Every targeted channel is checked first; a refusal sends nothing. Neither channel can read these
    prices back, so a write the channel accepted is reported as `applied: \"unverified\"`; `GET` on this
    path returns Repull’s copy of what it sent, with `sentAt`.

    Beta: enabled per workspace (`403 feature_not_enabled` otherwise). For discounts on every channel,
    use `PUT /v1/listings/{id}/pricing/length-of-stay`.

    Args:
        id (int):
        body (SetLengthOfStayPricesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetLengthOfStayPricesResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
