from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_length_of_stay_discounts_body import SetLengthOfStayDiscountsBody
from ...models.set_length_of_stay_discounts_response_200 import SetLengthOfStayDiscountsResponse200
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: SetLengthOfStayDiscountsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/listings/{id}/pricing/length-of-stay".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SetLengthOfStayDiscountsResponse200 | None:
    if response.status_code == 200:
        response_200 = SetLengthOfStayDiscountsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SetLengthOfStayDiscountsResponse200]:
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
    body: SetLengthOfStayDiscountsBody,

) -> Response[Error | SetLengthOfStayDiscountsResponse200]:
    """ Set length-of-stay discounts

     Sets the listing's length-of-stay discounts once for Airbnb, Booking.com and Vrbo. The request
    replaces the whole set; `[]` removes every tier.

    - **Booking.com**: one promotion per tier on the listing's room (tiers up to 30 nights).
    - **Airbnb**: one length-of-stay discount per tier. Other length-of-stay discounts on the listing
    are removed; last-minute and early-bird discounts are kept.
    - **Vrbo**: only the weekly (7 nights) and monthly (28 nights) discounts.

    Every channel in `channels` (default: every connected channel) is checked first. If one can't take
    the whole set, the answer is a 422 and nothing is changed on any channel. After that, `results` says
    what each channel did.

    `weeklyDiscount` and `monthlyDiscount` on `PATCH /v1/listings/{id}` stay matched to the 7- and
    28-night tiers, both ways, and `GET /v1/quotes` applies the best tier a stay reaches. A later
    publish sends the same tiers.

    Args:
        id (int):
        body (SetLengthOfStayDiscountsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetLengthOfStayDiscountsResponse200]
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
    body: SetLengthOfStayDiscountsBody,

) -> Error | SetLengthOfStayDiscountsResponse200 | None:
    """ Set length-of-stay discounts

     Sets the listing's length-of-stay discounts once for Airbnb, Booking.com and Vrbo. The request
    replaces the whole set; `[]` removes every tier.

    - **Booking.com**: one promotion per tier on the listing's room (tiers up to 30 nights).
    - **Airbnb**: one length-of-stay discount per tier. Other length-of-stay discounts on the listing
    are removed; last-minute and early-bird discounts are kept.
    - **Vrbo**: only the weekly (7 nights) and monthly (28 nights) discounts.

    Every channel in `channels` (default: every connected channel) is checked first. If one can't take
    the whole set, the answer is a 422 and nothing is changed on any channel. After that, `results` says
    what each channel did.

    `weeklyDiscount` and `monthlyDiscount` on `PATCH /v1/listings/{id}` stay matched to the 7- and
    28-night tiers, both ways, and `GET /v1/quotes` applies the best tier a stay reaches. A later
    publish sends the same tiers.

    Args:
        id (int):
        body (SetLengthOfStayDiscountsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetLengthOfStayDiscountsResponse200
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
    body: SetLengthOfStayDiscountsBody,

) -> Response[Error | SetLengthOfStayDiscountsResponse200]:
    """ Set length-of-stay discounts

     Sets the listing's length-of-stay discounts once for Airbnb, Booking.com and Vrbo. The request
    replaces the whole set; `[]` removes every tier.

    - **Booking.com**: one promotion per tier on the listing's room (tiers up to 30 nights).
    - **Airbnb**: one length-of-stay discount per tier. Other length-of-stay discounts on the listing
    are removed; last-minute and early-bird discounts are kept.
    - **Vrbo**: only the weekly (7 nights) and monthly (28 nights) discounts.

    Every channel in `channels` (default: every connected channel) is checked first. If one can't take
    the whole set, the answer is a 422 and nothing is changed on any channel. After that, `results` says
    what each channel did.

    `weeklyDiscount` and `monthlyDiscount` on `PATCH /v1/listings/{id}` stay matched to the 7- and
    28-night tiers, both ways, and `GET /v1/quotes` applies the best tier a stay reaches. A later
    publish sends the same tiers.

    Args:
        id (int):
        body (SetLengthOfStayDiscountsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetLengthOfStayDiscountsResponse200]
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
    body: SetLengthOfStayDiscountsBody,

) -> Error | SetLengthOfStayDiscountsResponse200 | None:
    """ Set length-of-stay discounts

     Sets the listing's length-of-stay discounts once for Airbnb, Booking.com and Vrbo. The request
    replaces the whole set; `[]` removes every tier.

    - **Booking.com**: one promotion per tier on the listing's room (tiers up to 30 nights).
    - **Airbnb**: one length-of-stay discount per tier. Other length-of-stay discounts on the listing
    are removed; last-minute and early-bird discounts are kept.
    - **Vrbo**: only the weekly (7 nights) and monthly (28 nights) discounts.

    Every channel in `channels` (default: every connected channel) is checked first. If one can't take
    the whole set, the answer is a 422 and nothing is changed on any channel. After that, `results` says
    what each channel did.

    `weeklyDiscount` and `monthlyDiscount` on `PATCH /v1/listings/{id}` stay matched to the 7- and
    28-night tiers, both ways, and `GET /v1/quotes` applies the best tier a stay reaches. A later
    publish sends the same tiers.

    Args:
        id (int):
        body (SetLengthOfStayDiscountsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetLengthOfStayDiscountsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
