from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_airbnb_house_rules_response_200 import GetAirbnbHouseRulesResponse200
from ...models.get_airbnb_house_rules_source import GetAirbnbHouseRulesSource
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    source: GetAirbnbHouseRulesSource | Unset = GetAirbnbHouseRulesSource.STORED,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_source: str | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = source.value

    params["source"] = json_source


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}/house-rules".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetAirbnbHouseRulesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAirbnbHouseRulesResponse200.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetAirbnbHouseRulesResponse200]:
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
    source: GetAirbnbHouseRulesSource | Unset = GetAirbnbHouseRulesSource.STORED,

) -> Response[Error | GetAirbnbHouseRulesResponse200]:
    r""" Get Airbnb house rules

     The listing's house rules under the names Vrbo's `GET /v1/channels/vrbo/listings/{id}/house-rules`
    uses: check-in and check-out times, guest capacity, whether children, infants, pets, smoking and
    events are allowed, Airbnb's \"things to know\" (`expectations`), and the written rules per
    language. It also has the rules Airbnb keeps on the listing itself: the requests during the stay
    (`requestsDuringStay`), local rules from a homeowners association or the local government
    (`localRules`) and quiet hours (`quietHours`). `contentReview` is Airbnb's review of the written
    rules — what it flagged and how to fix it (`GET …/content-reviews` has the full detail). **Repull's
    stored copy**, like every Airbnb read: check `dataFreshness` before treating a value as current.
    `POST /v1/listings/{id}/pull/airbnb` refreshes it from Airbnb. `?source=live` reads the request
    fields from Airbnb now.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    **Grouped listings:** when Airbnb has grouped the listing into a property (`airbnbPropertyId`), the
    fields the property owns are read live from it and named in `propertyFields`.

    Args:
        id (str):
        source (GetAirbnbHouseRulesSource | Unset):  Default: GetAirbnbHouseRulesSource.STORED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbHouseRulesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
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
    source: GetAirbnbHouseRulesSource | Unset = GetAirbnbHouseRulesSource.STORED,

) -> Error | GetAirbnbHouseRulesResponse200 | None:
    r""" Get Airbnb house rules

     The listing's house rules under the names Vrbo's `GET /v1/channels/vrbo/listings/{id}/house-rules`
    uses: check-in and check-out times, guest capacity, whether children, infants, pets, smoking and
    events are allowed, Airbnb's \"things to know\" (`expectations`), and the written rules per
    language. It also has the rules Airbnb keeps on the listing itself: the requests during the stay
    (`requestsDuringStay`), local rules from a homeowners association or the local government
    (`localRules`) and quiet hours (`quietHours`). `contentReview` is Airbnb's review of the written
    rules — what it flagged and how to fix it (`GET …/content-reviews` has the full detail). **Repull's
    stored copy**, like every Airbnb read: check `dataFreshness` before treating a value as current.
    `POST /v1/listings/{id}/pull/airbnb` refreshes it from Airbnb. `?source=live` reads the request
    fields from Airbnb now.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    **Grouped listings:** when Airbnb has grouped the listing into a property (`airbnbPropertyId`), the
    fields the property owns are read live from it and named in `propertyFields`.

    Args:
        id (str):
        source (GetAirbnbHouseRulesSource | Unset):  Default: GetAirbnbHouseRulesSource.STORED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbHouseRulesResponse200
     """


    return sync_detailed(
        id=id,
client=client,
source=source,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    source: GetAirbnbHouseRulesSource | Unset = GetAirbnbHouseRulesSource.STORED,

) -> Response[Error | GetAirbnbHouseRulesResponse200]:
    r""" Get Airbnb house rules

     The listing's house rules under the names Vrbo's `GET /v1/channels/vrbo/listings/{id}/house-rules`
    uses: check-in and check-out times, guest capacity, whether children, infants, pets, smoking and
    events are allowed, Airbnb's \"things to know\" (`expectations`), and the written rules per
    language. It also has the rules Airbnb keeps on the listing itself: the requests during the stay
    (`requestsDuringStay`), local rules from a homeowners association or the local government
    (`localRules`) and quiet hours (`quietHours`). `contentReview` is Airbnb's review of the written
    rules — what it flagged and how to fix it (`GET …/content-reviews` has the full detail). **Repull's
    stored copy**, like every Airbnb read: check `dataFreshness` before treating a value as current.
    `POST /v1/listings/{id}/pull/airbnb` refreshes it from Airbnb. `?source=live` reads the request
    fields from Airbnb now.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    **Grouped listings:** when Airbnb has grouped the listing into a property (`airbnbPropertyId`), the
    fields the property owns are read live from it and named in `propertyFields`.

    Args:
        id (str):
        source (GetAirbnbHouseRulesSource | Unset):  Default: GetAirbnbHouseRulesSource.STORED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbHouseRulesResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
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
    source: GetAirbnbHouseRulesSource | Unset = GetAirbnbHouseRulesSource.STORED,

) -> Error | GetAirbnbHouseRulesResponse200 | None:
    r""" Get Airbnb house rules

     The listing's house rules under the names Vrbo's `GET /v1/channels/vrbo/listings/{id}/house-rules`
    uses: check-in and check-out times, guest capacity, whether children, infants, pets, smoking and
    events are allowed, Airbnb's \"things to know\" (`expectations`), and the written rules per
    language. It also has the rules Airbnb keeps on the listing itself: the requests during the stay
    (`requestsDuringStay`), local rules from a homeowners association or the local government
    (`localRules`) and quiet hours (`quietHours`). `contentReview` is Airbnb's review of the written
    rules — what it flagged and how to fix it (`GET …/content-reviews` has the full detail). **Repull's
    stored copy**, like every Airbnb read: check `dataFreshness` before treating a value as current.
    `POST /v1/listings/{id}/pull/airbnb` refreshes it from Airbnb. `?source=live` reads the request
    fields from Airbnb now.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    **Grouped listings:** when Airbnb has grouped the listing into a property (`airbnbPropertyId`), the
    fields the property owns are read live from it and named in `propertyFields`.

    Args:
        id (str):
        source (GetAirbnbHouseRulesSource | Unset):  Default: GetAirbnbHouseRulesSource.STORED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbHouseRulesResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
source=source,

    )).parsed
