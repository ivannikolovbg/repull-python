from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_listing_base_rates_channel import GetListingBaseRatesChannel
from ...models.get_listing_base_rates_response_200 import GetListingBaseRatesResponse200
from ...types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime



def _get_kwargs(
    id: str,
    *,
    vrbo_listing_number: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    channel: GetListingBaseRatesChannel | Unset = GetListingBaseRatesChannel.VRBO,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["vrboListingNumber"] = vrbo_listing_number

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_channel: str | Unset = UNSET
    if not isinstance(channel, Unset):
        json_channel = channel.value

    params["channel"] = json_channel


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}/base-rates".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetListingBaseRatesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetListingBaseRatesResponse200.from_dict(response.json())



        return response_200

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if response.status_code == 504:
        response_504 = Error.from_dict(response.json())



        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetListingBaseRatesResponse200]:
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
    vrbo_listing_number: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    channel: GetListingBaseRatesChannel | Unset = GetListingBaseRatesChannel.VRBO,

) -> Response[Error | GetListingBaseRatesResponse200]:
    """ Get the listing's base rates (Vrbo)

     Per night over a date range: the nightly rate, its weekday, the weekly (7–27 nights) and monthly
    (28+ nights) stay discounts and the minimum stay, read live from Vrbo. Same Vrbo calls and the same
    answer as `/v1/channels/vrbo/listings/{id}/rates`.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        channel (GetListingBaseRatesChannel | Unset):  Default: GetListingBaseRatesChannel.VRBO.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingBaseRatesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
vrbo_listing_number=vrbo_listing_number,
from_=from_,
to=to,
channel=channel,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    vrbo_listing_number: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    channel: GetListingBaseRatesChannel | Unset = GetListingBaseRatesChannel.VRBO,

) -> Error | GetListingBaseRatesResponse200 | None:
    """ Get the listing's base rates (Vrbo)

     Per night over a date range: the nightly rate, its weekday, the weekly (7–27 nights) and monthly
    (28+ nights) stay discounts and the minimum stay, read live from Vrbo. Same Vrbo calls and the same
    answer as `/v1/channels/vrbo/listings/{id}/rates`.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        channel (GetListingBaseRatesChannel | Unset):  Default: GetListingBaseRatesChannel.VRBO.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingBaseRatesResponse200
     """


    return sync_detailed(
        id=id,
client=client,
vrbo_listing_number=vrbo_listing_number,
from_=from_,
to=to,
channel=channel,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    vrbo_listing_number: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    channel: GetListingBaseRatesChannel | Unset = GetListingBaseRatesChannel.VRBO,

) -> Response[Error | GetListingBaseRatesResponse200]:
    """ Get the listing's base rates (Vrbo)

     Per night over a date range: the nightly rate, its weekday, the weekly (7–27 nights) and monthly
    (28+ nights) stay discounts and the minimum stay, read live from Vrbo. Same Vrbo calls and the same
    answer as `/v1/channels/vrbo/listings/{id}/rates`.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        channel (GetListingBaseRatesChannel | Unset):  Default: GetListingBaseRatesChannel.VRBO.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingBaseRatesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
vrbo_listing_number=vrbo_listing_number,
from_=from_,
to=to,
channel=channel,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    vrbo_listing_number: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    channel: GetListingBaseRatesChannel | Unset = GetListingBaseRatesChannel.VRBO,

) -> Error | GetListingBaseRatesResponse200 | None:
    """ Get the listing's base rates (Vrbo)

     Per night over a date range: the nightly rate, its weekday, the weekly (7–27 nights) and monthly
    (28+ nights) stay discounts and the minimum stay, read live from Vrbo. Same Vrbo calls and the same
    answer as `/v1/channels/vrbo/listings/{id}/rates`.

    Args:
        id (str):
        vrbo_listing_number (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        channel (GetListingBaseRatesChannel | Unset):  Default: GetListingBaseRatesChannel.VRBO.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingBaseRatesResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
vrbo_listing_number=vrbo_listing_number,
from_=from_,
to=to,
channel=channel,

    )).parsed
