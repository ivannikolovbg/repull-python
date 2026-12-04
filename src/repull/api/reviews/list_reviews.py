from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_reviews_platform import ListReviewsPlatform
from ...models.list_reviews_reviewer_role import ListReviewsReviewerRole
from ...models.list_reviews_status import ListReviewsStatus
from ...models.review_list_response import ReviewListResponse
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    account: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 20,
    platform: ListReviewsPlatform | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    rating_min: float | Unset = UNSET,
    rating_max: float | Unset = UNSET,
    status: ListReviewsStatus | Unset = UNSET,
    reviewer_role: ListReviewsReviewerRole | Unset = ListReviewsReviewerRole.GUEST,
    x_schema: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_schema, Unset):
        headers["X-Schema"] = x_schema



    

    params: dict[str, Any] = {}

    params["account"] = account

    params["cursor"] = cursor

    params["offset"] = offset

    params["limit"] = limit

    json_platform: str | Unset = UNSET
    if not isinstance(platform, Unset):
        json_platform = platform.value

    params["platform"] = json_platform

    params["listingId"] = listing_id

    params["rating_min"] = rating_min

    params["rating_max"] = rating_max

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    json_reviewer_role: str | Unset = UNSET
    if not isinstance(reviewer_role, Unset):
        json_reviewer_role = reviewer_role.value

    params["reviewerRole"] = json_reviewer_role


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/reviews",
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ReviewListResponse | None:
    if response.status_code == 200:
        response_200 = ReviewListResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ReviewListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    account: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 20,
    platform: ListReviewsPlatform | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    rating_min: float | Unset = UNSET,
    rating_max: float | Unset = UNSET,
    status: ListReviewsStatus | Unset = UNSET,
    reviewer_role: ListReviewsReviewerRole | Unset = ListReviewsReviewerRole.GUEST,
    x_schema: str | Unset = UNSET,

) -> Response[Error | ReviewListResponse]:
    """ List reviews

     Cursor-paginated guest + host review stream for the workspace. This surface returns the complete
    cross-channel history — separate from `/v1/channels/airbnb/reviews` which hits Airbnb live.

    `?offset=` is also accepted as a first-class alias for shallow paging (0..10000) — see the `offset`
    parameter below. Mutually exclusive with `cursor`.

    **Reviews from a connected PMS** (Guesty, Hostaway, Hospitable) are in the same stream, with `pms`
    naming the PMS and `platform` the channel the guest wrote on (so `platform=airbnb` includes Airbnb
    reviews relayed by a PMS). They arrive with the PMS's first import and then within 30 minutes of the
    PMS receiving them. When the same stay's review comes both from a channel you connected directly and
    from a PMS, it is returned once: the channel's copy wins.

    Filters: `platform` (`airbnb`|`booking`|`vrbo`|`expedia`), `listing_id` (internal Repull listing
    id), `rating_min` / `rating_max` (inclusive bounds, 0..5), `status`
    (`responded`|`unanswered`|`all`), `reviewer_role` (`guest` (default) | `host` | `all`).

    **Inactive listings:** reviews of inactive listings are left out of the page and of
    `pagination.total`. Filtering by an inactive `listing_id` returns `403 listing_inactive`. Inactive
    listings keep syncing; activate the listing to use it here.

    Args:
        account (str | Unset):  Example: airbnb:79730216.
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 20.
        platform (ListReviewsPlatform | Unset):
        listing_id (int | Unset):
        rating_min (float | Unset):
        rating_max (float | Unset):
        status (ListReviewsStatus | Unset):
        reviewer_role (ListReviewsReviewerRole | Unset):  Default: ListReviewsReviewerRole.GUEST.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReviewListResponse]
     """


    kwargs = _get_kwargs(
        account=account,
cursor=cursor,
offset=offset,
limit=limit,
platform=platform,
listing_id=listing_id,
rating_min=rating_min,
rating_max=rating_max,
status=status,
reviewer_role=reviewer_role,
x_schema=x_schema,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    account: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 20,
    platform: ListReviewsPlatform | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    rating_min: float | Unset = UNSET,
    rating_max: float | Unset = UNSET,
    status: ListReviewsStatus | Unset = UNSET,
    reviewer_role: ListReviewsReviewerRole | Unset = ListReviewsReviewerRole.GUEST,
    x_schema: str | Unset = UNSET,

) -> Error | ReviewListResponse | None:
    """ List reviews

     Cursor-paginated guest + host review stream for the workspace. This surface returns the complete
    cross-channel history — separate from `/v1/channels/airbnb/reviews` which hits Airbnb live.

    `?offset=` is also accepted as a first-class alias for shallow paging (0..10000) — see the `offset`
    parameter below. Mutually exclusive with `cursor`.

    **Reviews from a connected PMS** (Guesty, Hostaway, Hospitable) are in the same stream, with `pms`
    naming the PMS and `platform` the channel the guest wrote on (so `platform=airbnb` includes Airbnb
    reviews relayed by a PMS). They arrive with the PMS's first import and then within 30 minutes of the
    PMS receiving them. When the same stay's review comes both from a channel you connected directly and
    from a PMS, it is returned once: the channel's copy wins.

    Filters: `platform` (`airbnb`|`booking`|`vrbo`|`expedia`), `listing_id` (internal Repull listing
    id), `rating_min` / `rating_max` (inclusive bounds, 0..5), `status`
    (`responded`|`unanswered`|`all`), `reviewer_role` (`guest` (default) | `host` | `all`).

    **Inactive listings:** reviews of inactive listings are left out of the page and of
    `pagination.total`. Filtering by an inactive `listing_id` returns `403 listing_inactive`. Inactive
    listings keep syncing; activate the listing to use it here.

    Args:
        account (str | Unset):  Example: airbnb:79730216.
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 20.
        platform (ListReviewsPlatform | Unset):
        listing_id (int | Unset):
        rating_min (float | Unset):
        rating_max (float | Unset):
        status (ListReviewsStatus | Unset):
        reviewer_role (ListReviewsReviewerRole | Unset):  Default: ListReviewsReviewerRole.GUEST.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReviewListResponse
     """


    return sync_detailed(
        client=client,
account=account,
cursor=cursor,
offset=offset,
limit=limit,
platform=platform,
listing_id=listing_id,
rating_min=rating_min,
rating_max=rating_max,
status=status,
reviewer_role=reviewer_role,
x_schema=x_schema,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    account: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 20,
    platform: ListReviewsPlatform | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    rating_min: float | Unset = UNSET,
    rating_max: float | Unset = UNSET,
    status: ListReviewsStatus | Unset = UNSET,
    reviewer_role: ListReviewsReviewerRole | Unset = ListReviewsReviewerRole.GUEST,
    x_schema: str | Unset = UNSET,

) -> Response[Error | ReviewListResponse]:
    """ List reviews

     Cursor-paginated guest + host review stream for the workspace. This surface returns the complete
    cross-channel history — separate from `/v1/channels/airbnb/reviews` which hits Airbnb live.

    `?offset=` is also accepted as a first-class alias for shallow paging (0..10000) — see the `offset`
    parameter below. Mutually exclusive with `cursor`.

    **Reviews from a connected PMS** (Guesty, Hostaway, Hospitable) are in the same stream, with `pms`
    naming the PMS and `platform` the channel the guest wrote on (so `platform=airbnb` includes Airbnb
    reviews relayed by a PMS). They arrive with the PMS's first import and then within 30 minutes of the
    PMS receiving them. When the same stay's review comes both from a channel you connected directly and
    from a PMS, it is returned once: the channel's copy wins.

    Filters: `platform` (`airbnb`|`booking`|`vrbo`|`expedia`), `listing_id` (internal Repull listing
    id), `rating_min` / `rating_max` (inclusive bounds, 0..5), `status`
    (`responded`|`unanswered`|`all`), `reviewer_role` (`guest` (default) | `host` | `all`).

    **Inactive listings:** reviews of inactive listings are left out of the page and of
    `pagination.total`. Filtering by an inactive `listing_id` returns `403 listing_inactive`. Inactive
    listings keep syncing; activate the listing to use it here.

    Args:
        account (str | Unset):  Example: airbnb:79730216.
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 20.
        platform (ListReviewsPlatform | Unset):
        listing_id (int | Unset):
        rating_min (float | Unset):
        rating_max (float | Unset):
        status (ListReviewsStatus | Unset):
        reviewer_role (ListReviewsReviewerRole | Unset):  Default: ListReviewsReviewerRole.GUEST.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReviewListResponse]
     """


    kwargs = _get_kwargs(
        account=account,
cursor=cursor,
offset=offset,
limit=limit,
platform=platform,
listing_id=listing_id,
rating_min=rating_min,
rating_max=rating_max,
status=status,
reviewer_role=reviewer_role,
x_schema=x_schema,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    account: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 20,
    platform: ListReviewsPlatform | Unset = UNSET,
    listing_id: int | Unset = UNSET,
    rating_min: float | Unset = UNSET,
    rating_max: float | Unset = UNSET,
    status: ListReviewsStatus | Unset = UNSET,
    reviewer_role: ListReviewsReviewerRole | Unset = ListReviewsReviewerRole.GUEST,
    x_schema: str | Unset = UNSET,

) -> Error | ReviewListResponse | None:
    """ List reviews

     Cursor-paginated guest + host review stream for the workspace. This surface returns the complete
    cross-channel history — separate from `/v1/channels/airbnb/reviews` which hits Airbnb live.

    `?offset=` is also accepted as a first-class alias for shallow paging (0..10000) — see the `offset`
    parameter below. Mutually exclusive with `cursor`.

    **Reviews from a connected PMS** (Guesty, Hostaway, Hospitable) are in the same stream, with `pms`
    naming the PMS and `platform` the channel the guest wrote on (so `platform=airbnb` includes Airbnb
    reviews relayed by a PMS). They arrive with the PMS's first import and then within 30 minutes of the
    PMS receiving them. When the same stay's review comes both from a channel you connected directly and
    from a PMS, it is returned once: the channel's copy wins.

    Filters: `platform` (`airbnb`|`booking`|`vrbo`|`expedia`), `listing_id` (internal Repull listing
    id), `rating_min` / `rating_max` (inclusive bounds, 0..5), `status`
    (`responded`|`unanswered`|`all`), `reviewer_role` (`guest` (default) | `host` | `all`).

    **Inactive listings:** reviews of inactive listings are left out of the page and of
    `pagination.total`. Filtering by an inactive `listing_id` returns `403 listing_inactive`. Inactive
    listings keep syncing; activate the listing to use it here.

    Args:
        account (str | Unset):  Example: airbnb:79730216.
        cursor (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 20.
        platform (ListReviewsPlatform | Unset):
        listing_id (int | Unset):
        rating_min (float | Unset):
        rating_max (float | Unset):
        status (ListReviewsStatus | Unset):
        reviewer_role (ListReviewsReviewerRole | Unset):  Default: ListReviewsReviewerRole.GUEST.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReviewListResponse
     """


    return (await asyncio_detailed(
        client=client,
account=account,
cursor=cursor,
offset=offset,
limit=limit,
platform=platform,
listing_id=listing_id,
rating_min=rating_min,
rating_max=rating_max,
status=status,
reviewer_role=reviewer_role,
x_schema=x_schema,

    )).parsed
