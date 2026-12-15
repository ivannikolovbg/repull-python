from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_airbnb_content_reviews_response_200 import GetAirbnbContentReviewsResponse200
from ...models.get_airbnb_content_reviews_source import GetAirbnbContentReviewsSource
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    field_types: str | Unset = UNSET,
    source: GetAirbnbContentReviewsSource | Unset = GetAirbnbContentReviewsSource.STORED,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["fieldTypes"] = field_types

    json_source: str | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = source.value

    params["source"] = json_source


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}/content-reviews".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetAirbnbContentReviewsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAirbnbContentReviewsResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetAirbnbContentReviewsResponse200]:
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
    field_types: str | Unset = UNSET,
    source: GetAirbnbContentReviewsSource | Unset = GetAirbnbContentReviewsSource.STORED,

) -> Response[Error | GetAirbnbContentReviewsResponse200]:
    """ Get Airbnb content review

     What Airbnb flagged in the text the host writes for guests — the house rules
    (`requests_during_stay`) and the checkout requests (`requests_before_checkout`) — with the exact
    flagged text, the issue type and how to fix it. A confirmed issue can lead to enforcement on the
    listing.

    By default this is **Repull's stored copy**, kept current by Airbnb's notifications and Repull's
    listing sync. `source=live` asks Airbnb now (and stores the answer). Works on Read only connections.

    `listing.content_review.status_changed` tells you when a review changes. Guide:
    https://repull.dev/docs/channels/airbnb/content-review.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        field_types (str | Unset):  Example: requests_during_stay.
        source (GetAirbnbContentReviewsSource | Unset):  Default:
            GetAirbnbContentReviewsSource.STORED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbContentReviewsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
field_types=field_types,
source=source,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    field_types: str | Unset = UNSET,
    source: GetAirbnbContentReviewsSource | Unset = GetAirbnbContentReviewsSource.STORED,

) -> Error | GetAirbnbContentReviewsResponse200 | None:
    """ Get Airbnb content review

     What Airbnb flagged in the text the host writes for guests — the house rules
    (`requests_during_stay`) and the checkout requests (`requests_before_checkout`) — with the exact
    flagged text, the issue type and how to fix it. A confirmed issue can lead to enforcement on the
    listing.

    By default this is **Repull's stored copy**, kept current by Airbnb's notifications and Repull's
    listing sync. `source=live` asks Airbnb now (and stores the answer). Works on Read only connections.

    `listing.content_review.status_changed` tells you when a review changes. Guide:
    https://repull.dev/docs/channels/airbnb/content-review.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        field_types (str | Unset):  Example: requests_during_stay.
        source (GetAirbnbContentReviewsSource | Unset):  Default:
            GetAirbnbContentReviewsSource.STORED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbContentReviewsResponse200
     """


    return sync_detailed(
        id=id,
client=client,
field_types=field_types,
source=source,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    field_types: str | Unset = UNSET,
    source: GetAirbnbContentReviewsSource | Unset = GetAirbnbContentReviewsSource.STORED,

) -> Response[Error | GetAirbnbContentReviewsResponse200]:
    """ Get Airbnb content review

     What Airbnb flagged in the text the host writes for guests — the house rules
    (`requests_during_stay`) and the checkout requests (`requests_before_checkout`) — with the exact
    flagged text, the issue type and how to fix it. A confirmed issue can lead to enforcement on the
    listing.

    By default this is **Repull's stored copy**, kept current by Airbnb's notifications and Repull's
    listing sync. `source=live` asks Airbnb now (and stores the answer). Works on Read only connections.

    `listing.content_review.status_changed` tells you when a review changes. Guide:
    https://repull.dev/docs/channels/airbnb/content-review.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        field_types (str | Unset):  Example: requests_during_stay.
        source (GetAirbnbContentReviewsSource | Unset):  Default:
            GetAirbnbContentReviewsSource.STORED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbContentReviewsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
field_types=field_types,
source=source,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    field_types: str | Unset = UNSET,
    source: GetAirbnbContentReviewsSource | Unset = GetAirbnbContentReviewsSource.STORED,

) -> Error | GetAirbnbContentReviewsResponse200 | None:
    """ Get Airbnb content review

     What Airbnb flagged in the text the host writes for guests — the house rules
    (`requests_during_stay`) and the checkout requests (`requests_before_checkout`) — with the exact
    flagged text, the issue type and how to fix it. A confirmed issue can lead to enforcement on the
    listing.

    By default this is **Repull's stored copy**, kept current by Airbnb's notifications and Repull's
    listing sync. `source=live` asks Airbnb now (and stores the answer). Works on Read only connections.

    `listing.content_review.status_changed` tells you when a review changes. Guide:
    https://repull.dev/docs/channels/airbnb/content-review.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        field_types (str | Unset):  Example: requests_during_stay.
        source (GetAirbnbContentReviewsSource | Unset):  Default:
            GetAirbnbContentReviewsSource.STORED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbContentReviewsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
field_types=field_types,
source=source,

    )).parsed
