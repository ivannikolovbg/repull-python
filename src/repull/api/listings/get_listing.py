from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_listing_response_200 import GetListingResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    include: str | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_schema, Unset):
        headers["X-Schema"] = x_schema



    

    params: dict[str, Any] = {}

    params["include"] = include


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/listings/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetListingResponse200 | None:
    if response.status_code == 200:
        response_200 = GetListingResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetListingResponse200]:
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
    include: str | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> Response[Error | GetListingResponse200]:
    """ Get a listing

     Fetch a single listing by id. Returns the same shape as one element of the `GET /v1/listings`
    response, so you can bind the result to the same model. Cross-tenant access (a listing that belongs
    to a different workspace) returns 404 — never 403, never reveals the listing's existence.

    **Optional expansions:** Pass `?include=amenities` to enrich the response with the listing's amenity
    rows (`[]` when the listing has none). Pass `?include=content` for the rich content slab (summary,
    description, space, house rules, etc. — sourced from `listings_descriptions` for the `en` locale;
    `null` when no row is stored). Pass `?include=details` for the structural slab (bedrooms, bathrooms,
    person capacity, check-in window, wifi, house manual, etc.; `null` when no row is stored). Pass
    `?include=rooms` for rooms and beds, `policies` for cancellation, house rules, check-in/out and
    guest rules, `rules` for stay rules (min/max nights, booking window, notice, preparation time),
    `pricing` for standing prices and discounts, `fees` and `taxes` for every fee and tax in one shape
    whatever channel or PMS the listing comes from, and `photos`. Combine comma-separated, e.g.
    `?include=content,details,rooms,policies,pricing,fees,taxes`. The default response stays lean;
    consumers must opt in.

    **Airbnb listings:** a section the listing has no copy of its own for (an imported listing that was
    never pulled) is filled from its Airbnb copy — the same values `GET
    /v1/channels/airbnb/listings/{id}/details`, `/descriptions`, `/rooms`, `/photos`, `/booking-
    settings` and `/pricing` return — in the same shape as any other listing. `POST
    /v1/listings/{id}/pull/airbnb` makes it the listing's own copy. Airbnb listings also carry
    `airbnbStanding` (Guest Favorite, quality score, Superhost) and
    `airbnbAccess.accounts[].isSuperhost`.

    **Channel listing ids:** `{id}` is the Repull listing id. A channel's own listing id (e.g. an Airbnb
    listing number) returns `422 invalid_params`; when it is one of this workspace's listings, `message`
    names its Repull id and `did_you_mean` is the same path with that id.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):
        include (str | Unset):  Example: content,details.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
include=include,
x_schema=x_schema,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: str | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> Error | GetListingResponse200 | None:
    """ Get a listing

     Fetch a single listing by id. Returns the same shape as one element of the `GET /v1/listings`
    response, so you can bind the result to the same model. Cross-tenant access (a listing that belongs
    to a different workspace) returns 404 — never 403, never reveals the listing's existence.

    **Optional expansions:** Pass `?include=amenities` to enrich the response with the listing's amenity
    rows (`[]` when the listing has none). Pass `?include=content` for the rich content slab (summary,
    description, space, house rules, etc. — sourced from `listings_descriptions` for the `en` locale;
    `null` when no row is stored). Pass `?include=details` for the structural slab (bedrooms, bathrooms,
    person capacity, check-in window, wifi, house manual, etc.; `null` when no row is stored). Pass
    `?include=rooms` for rooms and beds, `policies` for cancellation, house rules, check-in/out and
    guest rules, `rules` for stay rules (min/max nights, booking window, notice, preparation time),
    `pricing` for standing prices and discounts, `fees` and `taxes` for every fee and tax in one shape
    whatever channel or PMS the listing comes from, and `photos`. Combine comma-separated, e.g.
    `?include=content,details,rooms,policies,pricing,fees,taxes`. The default response stays lean;
    consumers must opt in.

    **Airbnb listings:** a section the listing has no copy of its own for (an imported listing that was
    never pulled) is filled from its Airbnb copy — the same values `GET
    /v1/channels/airbnb/listings/{id}/details`, `/descriptions`, `/rooms`, `/photos`, `/booking-
    settings` and `/pricing` return — in the same shape as any other listing. `POST
    /v1/listings/{id}/pull/airbnb` makes it the listing's own copy. Airbnb listings also carry
    `airbnbStanding` (Guest Favorite, quality score, Superhost) and
    `airbnbAccess.accounts[].isSuperhost`.

    **Channel listing ids:** `{id}` is the Repull listing id. A channel's own listing id (e.g. an Airbnb
    listing number) returns `422 invalid_params`; when it is one of this workspace's listings, `message`
    names its Repull id and `did_you_mean` is the same path with that id.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):
        include (str | Unset):  Example: content,details.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingResponse200
     """


    return sync_detailed(
        id=id,
client=client,
include=include,
x_schema=x_schema,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: str | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> Response[Error | GetListingResponse200]:
    """ Get a listing

     Fetch a single listing by id. Returns the same shape as one element of the `GET /v1/listings`
    response, so you can bind the result to the same model. Cross-tenant access (a listing that belongs
    to a different workspace) returns 404 — never 403, never reveals the listing's existence.

    **Optional expansions:** Pass `?include=amenities` to enrich the response with the listing's amenity
    rows (`[]` when the listing has none). Pass `?include=content` for the rich content slab (summary,
    description, space, house rules, etc. — sourced from `listings_descriptions` for the `en` locale;
    `null` when no row is stored). Pass `?include=details` for the structural slab (bedrooms, bathrooms,
    person capacity, check-in window, wifi, house manual, etc.; `null` when no row is stored). Pass
    `?include=rooms` for rooms and beds, `policies` for cancellation, house rules, check-in/out and
    guest rules, `rules` for stay rules (min/max nights, booking window, notice, preparation time),
    `pricing` for standing prices and discounts, `fees` and `taxes` for every fee and tax in one shape
    whatever channel or PMS the listing comes from, and `photos`. Combine comma-separated, e.g.
    `?include=content,details,rooms,policies,pricing,fees,taxes`. The default response stays lean;
    consumers must opt in.

    **Airbnb listings:** a section the listing has no copy of its own for (an imported listing that was
    never pulled) is filled from its Airbnb copy — the same values `GET
    /v1/channels/airbnb/listings/{id}/details`, `/descriptions`, `/rooms`, `/photos`, `/booking-
    settings` and `/pricing` return — in the same shape as any other listing. `POST
    /v1/listings/{id}/pull/airbnb` makes it the listing's own copy. Airbnb listings also carry
    `airbnbStanding` (Guest Favorite, quality score, Superhost) and
    `airbnbAccess.accounts[].isSuperhost`.

    **Channel listing ids:** `{id}` is the Repull listing id. A channel's own listing id (e.g. an Airbnb
    listing number) returns `422 invalid_params`; when it is one of this workspace's listings, `message`
    names its Repull id and `did_you_mean` is the same path with that id.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):
        include (str | Unset):  Example: content,details.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetListingResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
include=include,
x_schema=x_schema,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    include: str | Unset = UNSET,
    x_schema: str | Unset = UNSET,

) -> Error | GetListingResponse200 | None:
    """ Get a listing

     Fetch a single listing by id. Returns the same shape as one element of the `GET /v1/listings`
    response, so you can bind the result to the same model. Cross-tenant access (a listing that belongs
    to a different workspace) returns 404 — never 403, never reveals the listing's existence.

    **Optional expansions:** Pass `?include=amenities` to enrich the response with the listing's amenity
    rows (`[]` when the listing has none). Pass `?include=content` for the rich content slab (summary,
    description, space, house rules, etc. — sourced from `listings_descriptions` for the `en` locale;
    `null` when no row is stored). Pass `?include=details` for the structural slab (bedrooms, bathrooms,
    person capacity, check-in window, wifi, house manual, etc.; `null` when no row is stored). Pass
    `?include=rooms` for rooms and beds, `policies` for cancellation, house rules, check-in/out and
    guest rules, `rules` for stay rules (min/max nights, booking window, notice, preparation time),
    `pricing` for standing prices and discounts, `fees` and `taxes` for every fee and tax in one shape
    whatever channel or PMS the listing comes from, and `photos`. Combine comma-separated, e.g.
    `?include=content,details,rooms,policies,pricing,fees,taxes`. The default response stays lean;
    consumers must opt in.

    **Airbnb listings:** a section the listing has no copy of its own for (an imported listing that was
    never pulled) is filled from its Airbnb copy — the same values `GET
    /v1/channels/airbnb/listings/{id}/details`, `/descriptions`, `/rooms`, `/photos`, `/booking-
    settings` and `/pricing` return — in the same shape as any other listing. `POST
    /v1/listings/{id}/pull/airbnb` makes it the listing's own copy. Airbnb listings also carry
    `airbnbStanding` (Guest Favorite, quality score, Superhost) and
    `airbnbAccess.accounts[].isSuperhost`.

    **Channel listing ids:** `{id}` is the Repull listing id. A channel's own listing id (e.g. an Airbnb
    listing number) returns `422 invalid_params`; when it is one of this workspace's listings, `message`
    names its Repull id and `did_you_mean` is the same path with that id.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    Args:
        id (int):
        include (str | Unset):  Example: content,details.
        x_schema (str | Unset):  Example: my-app-schema.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetListingResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
include=include,
x_schema=x_schema,

    )).parsed
