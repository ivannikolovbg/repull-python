from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_length_of_stay_prices_response_200 import GetLengthOfStayPricesResponse200
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/pricing/length-of-stay/prices".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetLengthOfStayPricesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetLengthOfStayPricesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetLengthOfStayPricesResponse200]:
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

) -> Response[Error | GetLengthOfStayPricesResponse200]:
    """ Read back the length-of-stay prices Repull sent (beta)

     Repull’s own copy of the length-of-stay prices it sent for this listing — NOT read from the channel.
    Neither Booking.com nor Airbnb can read length-of-stay prices back, so this is the only record of
    them: every write the channels answered (`PUT` on this path returning 200) is kept, and returned
    here newest first (the last 20), each with `sentAt`, the `rates` as sent, and each channel’s answer
    at the time. `source` is always `repull_copy`. A price changed since in the channel’s own extranet
    does not show here.

    Prices are as sent to Repull, in the listing currency; a channel in another currency received them
    converted.

    Beta: enabled per workspace (`403 feature_not_enabled` otherwise).

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLengthOfStayPricesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetLengthOfStayPricesResponse200 | None:
    """ Read back the length-of-stay prices Repull sent (beta)

     Repull’s own copy of the length-of-stay prices it sent for this listing — NOT read from the channel.
    Neither Booking.com nor Airbnb can read length-of-stay prices back, so this is the only record of
    them: every write the channels answered (`PUT` on this path returning 200) is kept, and returned
    here newest first (the last 20), each with `sentAt`, the `rates` as sent, and each channel’s answer
    at the time. `source` is always `repull_copy`. A price changed since in the channel’s own extranet
    does not show here.

    Prices are as sent to Repull, in the listing currency; a channel in another currency received them
    converted.

    Beta: enabled per workspace (`403 feature_not_enabled` otherwise).

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLengthOfStayPricesResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetLengthOfStayPricesResponse200]:
    """ Read back the length-of-stay prices Repull sent (beta)

     Repull’s own copy of the length-of-stay prices it sent for this listing — NOT read from the channel.
    Neither Booking.com nor Airbnb can read length-of-stay prices back, so this is the only record of
    them: every write the channels answered (`PUT` on this path returning 200) is kept, and returned
    here newest first (the last 20), each with `sentAt`, the `rates` as sent, and each channel’s answer
    at the time. `source` is always `repull_copy`. A price changed since in the channel’s own extranet
    does not show here.

    Prices are as sent to Repull, in the listing currency; a channel in another currency received them
    converted.

    Beta: enabled per workspace (`403 feature_not_enabled` otherwise).

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLengthOfStayPricesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetLengthOfStayPricesResponse200 | None:
    """ Read back the length-of-stay prices Repull sent (beta)

     Repull’s own copy of the length-of-stay prices it sent for this listing — NOT read from the channel.
    Neither Booking.com nor Airbnb can read length-of-stay prices back, so this is the only record of
    them: every write the channels answered (`PUT` on this path returning 200) is kept, and returned
    here newest first (the last 20), each with `sentAt`, the `rates` as sent, and each channel’s answer
    at the time. `source` is always `repull_copy`. A price changed since in the channel’s own extranet
    does not show here.

    Prices are as sent to Repull, in the listing currency; a channel in another currency received them
    converted.

    Beta: enabled per workspace (`403 feature_not_enabled` otherwise).

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLengthOfStayPricesResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
