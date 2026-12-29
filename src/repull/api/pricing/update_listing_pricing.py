from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_listing_pricing_body import UpdateListingPricingBody
from ...models.update_listing_pricing_response_200 import UpdateListingPricingResponse200
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateListingPricingBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/listings/{id}/pricing".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateListingPricingResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateListingPricingResponse200.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateListingPricingResponse200]:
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
    body: UpdateListingPricingBody,

) -> Response[Error | UpdateListingPricingResponse200]:
    """ Apply or remove seasonal rule groups on a listing

     Apply Airbnb seasonal rule groups to the listing over date ranges, or remove them. `type` is
    `seasonal_rules`, the only type this method writes.

    - `assignments`: `[{ ruleGroupId, startDate, endDate }]` — the group applies on those dates
    (inclusive).
    - `removals`: `[{ startDate, endDate }]` — no group on those dates. This is also how an assignment
    is shortened.

    Airbnb keeps one group per listing per date: a group applied over dates that already have one
    replaces it. Assignments are sent first, then removals, in the order given. Standard or LOS groups
    are picked from the listing's Airbnb pricing model; a listing on rate plans is `422`. The answer is
    the timeline read back from Airbnb. If Airbnb refuses an entry, the entries before it stay applied
    and the error says how many (`applied` and `total` on the error).

    Live: read from and written to Airbnb, nothing stored in Repull. Airbnb recommends at most 366
    groups and 3,000 rules per host. Creating and changing groups needs Airbnb to have enabled the
    seasonal-rules feature for the integration; until it has, writes answer `403
    airbnb_feature_not_enabled` (reads work).

    **Errors:** `403 airbnb_feature_not_enabled` (Airbnb has not enabled the feature for this
    integration yet; not about the host's connection, reconnecting will not help; the error carries
    `feature`). `422 invalid_params` (a field failed validation, named in `field`; nothing sent to
    Airbnb). `422 airbnb_rejected` (Airbnb refused the call; `message` is Airbnb's). `403
    insufficient_access` (the account is connected Read only or with Messaging & reviews; writes need
    Full access; nothing sent). `403 connection_reauth_required` (Airbnb no longer accepts the
    connection: reconnect the account; retrying will not help). `404 not_found` (`account` is not a
    connected Airbnb account of the workspace, or the listing has no Airbnb connection). `404
    no_connection` (the account's Airbnb connection is gone: reconnect it). `429 airbnb_rate_limited`,
    `502 airbnb_error` (retry). Guide: https://repull.dev/docs/channels/airbnb/seasonal-rule-groups

    Args:
        id (int):
        body (UpdateListingPricingBody):  Example: {'type': 'seasonal_rules', 'assignments':
            [{'ruleGroupId': '1234567', 'startDate': '2027-01-04', 'endDate': '2027-01-10'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateListingPricingResponse200]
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
    body: UpdateListingPricingBody,

) -> Error | UpdateListingPricingResponse200 | None:
    """ Apply or remove seasonal rule groups on a listing

     Apply Airbnb seasonal rule groups to the listing over date ranges, or remove them. `type` is
    `seasonal_rules`, the only type this method writes.

    - `assignments`: `[{ ruleGroupId, startDate, endDate }]` — the group applies on those dates
    (inclusive).
    - `removals`: `[{ startDate, endDate }]` — no group on those dates. This is also how an assignment
    is shortened.

    Airbnb keeps one group per listing per date: a group applied over dates that already have one
    replaces it. Assignments are sent first, then removals, in the order given. Standard or LOS groups
    are picked from the listing's Airbnb pricing model; a listing on rate plans is `422`. The answer is
    the timeline read back from Airbnb. If Airbnb refuses an entry, the entries before it stay applied
    and the error says how many (`applied` and `total` on the error).

    Live: read from and written to Airbnb, nothing stored in Repull. Airbnb recommends at most 366
    groups and 3,000 rules per host. Creating and changing groups needs Airbnb to have enabled the
    seasonal-rules feature for the integration; until it has, writes answer `403
    airbnb_feature_not_enabled` (reads work).

    **Errors:** `403 airbnb_feature_not_enabled` (Airbnb has not enabled the feature for this
    integration yet; not about the host's connection, reconnecting will not help; the error carries
    `feature`). `422 invalid_params` (a field failed validation, named in `field`; nothing sent to
    Airbnb). `422 airbnb_rejected` (Airbnb refused the call; `message` is Airbnb's). `403
    insufficient_access` (the account is connected Read only or with Messaging & reviews; writes need
    Full access; nothing sent). `403 connection_reauth_required` (Airbnb no longer accepts the
    connection: reconnect the account; retrying will not help). `404 not_found` (`account` is not a
    connected Airbnb account of the workspace, or the listing has no Airbnb connection). `404
    no_connection` (the account's Airbnb connection is gone: reconnect it). `429 airbnb_rate_limited`,
    `502 airbnb_error` (retry). Guide: https://repull.dev/docs/channels/airbnb/seasonal-rule-groups

    Args:
        id (int):
        body (UpdateListingPricingBody):  Example: {'type': 'seasonal_rules', 'assignments':
            [{'ruleGroupId': '1234567', 'startDate': '2027-01-04', 'endDate': '2027-01-10'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateListingPricingResponse200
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
    body: UpdateListingPricingBody,

) -> Response[Error | UpdateListingPricingResponse200]:
    """ Apply or remove seasonal rule groups on a listing

     Apply Airbnb seasonal rule groups to the listing over date ranges, or remove them. `type` is
    `seasonal_rules`, the only type this method writes.

    - `assignments`: `[{ ruleGroupId, startDate, endDate }]` — the group applies on those dates
    (inclusive).
    - `removals`: `[{ startDate, endDate }]` — no group on those dates. This is also how an assignment
    is shortened.

    Airbnb keeps one group per listing per date: a group applied over dates that already have one
    replaces it. Assignments are sent first, then removals, in the order given. Standard or LOS groups
    are picked from the listing's Airbnb pricing model; a listing on rate plans is `422`. The answer is
    the timeline read back from Airbnb. If Airbnb refuses an entry, the entries before it stay applied
    and the error says how many (`applied` and `total` on the error).

    Live: read from and written to Airbnb, nothing stored in Repull. Airbnb recommends at most 366
    groups and 3,000 rules per host. Creating and changing groups needs Airbnb to have enabled the
    seasonal-rules feature for the integration; until it has, writes answer `403
    airbnb_feature_not_enabled` (reads work).

    **Errors:** `403 airbnb_feature_not_enabled` (Airbnb has not enabled the feature for this
    integration yet; not about the host's connection, reconnecting will not help; the error carries
    `feature`). `422 invalid_params` (a field failed validation, named in `field`; nothing sent to
    Airbnb). `422 airbnb_rejected` (Airbnb refused the call; `message` is Airbnb's). `403
    insufficient_access` (the account is connected Read only or with Messaging & reviews; writes need
    Full access; nothing sent). `403 connection_reauth_required` (Airbnb no longer accepts the
    connection: reconnect the account; retrying will not help). `404 not_found` (`account` is not a
    connected Airbnb account of the workspace, or the listing has no Airbnb connection). `404
    no_connection` (the account's Airbnb connection is gone: reconnect it). `429 airbnb_rate_limited`,
    `502 airbnb_error` (retry). Guide: https://repull.dev/docs/channels/airbnb/seasonal-rule-groups

    Args:
        id (int):
        body (UpdateListingPricingBody):  Example: {'type': 'seasonal_rules', 'assignments':
            [{'ruleGroupId': '1234567', 'startDate': '2027-01-04', 'endDate': '2027-01-10'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateListingPricingResponse200]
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
    body: UpdateListingPricingBody,

) -> Error | UpdateListingPricingResponse200 | None:
    """ Apply or remove seasonal rule groups on a listing

     Apply Airbnb seasonal rule groups to the listing over date ranges, or remove them. `type` is
    `seasonal_rules`, the only type this method writes.

    - `assignments`: `[{ ruleGroupId, startDate, endDate }]` — the group applies on those dates
    (inclusive).
    - `removals`: `[{ startDate, endDate }]` — no group on those dates. This is also how an assignment
    is shortened.

    Airbnb keeps one group per listing per date: a group applied over dates that already have one
    replaces it. Assignments are sent first, then removals, in the order given. Standard or LOS groups
    are picked from the listing's Airbnb pricing model; a listing on rate plans is `422`. The answer is
    the timeline read back from Airbnb. If Airbnb refuses an entry, the entries before it stay applied
    and the error says how many (`applied` and `total` on the error).

    Live: read from and written to Airbnb, nothing stored in Repull. Airbnb recommends at most 366
    groups and 3,000 rules per host. Creating and changing groups needs Airbnb to have enabled the
    seasonal-rules feature for the integration; until it has, writes answer `403
    airbnb_feature_not_enabled` (reads work).

    **Errors:** `403 airbnb_feature_not_enabled` (Airbnb has not enabled the feature for this
    integration yet; not about the host's connection, reconnecting will not help; the error carries
    `feature`). `422 invalid_params` (a field failed validation, named in `field`; nothing sent to
    Airbnb). `422 airbnb_rejected` (Airbnb refused the call; `message` is Airbnb's). `403
    insufficient_access` (the account is connected Read only or with Messaging & reviews; writes need
    Full access; nothing sent). `403 connection_reauth_required` (Airbnb no longer accepts the
    connection: reconnect the account; retrying will not help). `404 not_found` (`account` is not a
    connected Airbnb account of the workspace, or the listing has no Airbnb connection). `404
    no_connection` (the account's Airbnb connection is gone: reconnect it). `429 airbnb_rate_limited`,
    `502 airbnb_error` (retry). Guide: https://repull.dev/docs/channels/airbnb/seasonal-rule-groups

    Args:
        id (int):
        body (UpdateListingPricingBody):  Example: {'type': 'seasonal_rules', 'assignments':
            [{'ruleGroupId': '1234567', 'startDate': '2027-01-04', 'endDate': '2027-01-10'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateListingPricingResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
