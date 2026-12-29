from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.replace_seasonal_rule_group_body import ReplaceSeasonalRuleGroupBody
from ...models.replace_seasonal_rule_group_pricing_model import ReplaceSeasonalRuleGroupPricingModel
from ...models.replace_seasonal_rule_group_response_200 import ReplaceSeasonalRuleGroupResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: ReplaceSeasonalRuleGroupBody,
    account: str | Unset = UNSET,
    pricing_model: ReplaceSeasonalRuleGroupPricingModel | Unset = ReplaceSeasonalRuleGroupPricingModel.STANDARD,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["account"] = account

    json_pricing_model: str | Unset = UNSET
    if not isinstance(pricing_model, Unset):
        json_pricing_model = pricing_model.value

    params["pricingModel"] = json_pricing_model


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/pricing/seasonal-rule-groups/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ReplaceSeasonalRuleGroupResponse200 | None:
    if response.status_code == 200:
        response_200 = ReplaceSeasonalRuleGroupResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ReplaceSeasonalRuleGroupResponse200]:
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
    body: ReplaceSeasonalRuleGroupBody,
    account: str | Unset = UNSET,
    pricing_model: ReplaceSeasonalRuleGroupPricingModel | Unset = ReplaceSeasonalRuleGroupPricingModel.STANDARD,

) -> Response[Error | ReplaceSeasonalRuleGroupResponse200]:
    """ Replace a seasonal rule group

     Change the rule group: only the fields you send (`title`, `color`, `pricingRules`) change. Airbnb
    replaces a group whole, so Repull reads the group from Airbnb first and sends everything else it
    holds unchanged — availability rules set on the group in Airbnb (minimum and maximum nights, closed
    for check-in or check-out) are kept. `pricingRules`, when sent, replaces the group's pricing rules
    as a list. The change applies on every listing and date the group is applied to. An empty body is
    `422`. If Airbnb's copy of the group cannot be read, nothing is changed (`502 airbnb_error`). Live:
    read from and written to Airbnb, nothing stored in Repull. Airbnb recommends at most 366 groups and
    3,000 rules per host. Creating and changing groups needs Airbnb to have enabled the seasonal-rules
    feature for the integration; until it has, writes answer `403 airbnb_feature_not_enabled` (reads
    work).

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
        id (str):
        account (str | Unset):  Example: airbnb:11122233.
        pricing_model (ReplaceSeasonalRuleGroupPricingModel | Unset):  Default:
            ReplaceSeasonalRuleGroupPricingModel.STANDARD.
        body (ReplaceSeasonalRuleGroupBody):  Example: {'title': 'Christmas week', 'color': 0,
            'pricingRules': [{'ruleType': 'SEASONAL_ADJUSTMENT', 'priceChange': 20, 'priceChangeType':
            'PERCENT'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplaceSeasonalRuleGroupResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
account=account,
pricing_model=pricing_model,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReplaceSeasonalRuleGroupBody,
    account: str | Unset = UNSET,
    pricing_model: ReplaceSeasonalRuleGroupPricingModel | Unset = ReplaceSeasonalRuleGroupPricingModel.STANDARD,

) -> Error | ReplaceSeasonalRuleGroupResponse200 | None:
    """ Replace a seasonal rule group

     Change the rule group: only the fields you send (`title`, `color`, `pricingRules`) change. Airbnb
    replaces a group whole, so Repull reads the group from Airbnb first and sends everything else it
    holds unchanged — availability rules set on the group in Airbnb (minimum and maximum nights, closed
    for check-in or check-out) are kept. `pricingRules`, when sent, replaces the group's pricing rules
    as a list. The change applies on every listing and date the group is applied to. An empty body is
    `422`. If Airbnb's copy of the group cannot be read, nothing is changed (`502 airbnb_error`). Live:
    read from and written to Airbnb, nothing stored in Repull. Airbnb recommends at most 366 groups and
    3,000 rules per host. Creating and changing groups needs Airbnb to have enabled the seasonal-rules
    feature for the integration; until it has, writes answer `403 airbnb_feature_not_enabled` (reads
    work).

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
        id (str):
        account (str | Unset):  Example: airbnb:11122233.
        pricing_model (ReplaceSeasonalRuleGroupPricingModel | Unset):  Default:
            ReplaceSeasonalRuleGroupPricingModel.STANDARD.
        body (ReplaceSeasonalRuleGroupBody):  Example: {'title': 'Christmas week', 'color': 0,
            'pricingRules': [{'ruleType': 'SEASONAL_ADJUSTMENT', 'priceChange': 20, 'priceChangeType':
            'PERCENT'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplaceSeasonalRuleGroupResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
account=account,
pricing_model=pricing_model,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReplaceSeasonalRuleGroupBody,
    account: str | Unset = UNSET,
    pricing_model: ReplaceSeasonalRuleGroupPricingModel | Unset = ReplaceSeasonalRuleGroupPricingModel.STANDARD,

) -> Response[Error | ReplaceSeasonalRuleGroupResponse200]:
    """ Replace a seasonal rule group

     Change the rule group: only the fields you send (`title`, `color`, `pricingRules`) change. Airbnb
    replaces a group whole, so Repull reads the group from Airbnb first and sends everything else it
    holds unchanged — availability rules set on the group in Airbnb (minimum and maximum nights, closed
    for check-in or check-out) are kept. `pricingRules`, when sent, replaces the group's pricing rules
    as a list. The change applies on every listing and date the group is applied to. An empty body is
    `422`. If Airbnb's copy of the group cannot be read, nothing is changed (`502 airbnb_error`). Live:
    read from and written to Airbnb, nothing stored in Repull. Airbnb recommends at most 366 groups and
    3,000 rules per host. Creating and changing groups needs Airbnb to have enabled the seasonal-rules
    feature for the integration; until it has, writes answer `403 airbnb_feature_not_enabled` (reads
    work).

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
        id (str):
        account (str | Unset):  Example: airbnb:11122233.
        pricing_model (ReplaceSeasonalRuleGroupPricingModel | Unset):  Default:
            ReplaceSeasonalRuleGroupPricingModel.STANDARD.
        body (ReplaceSeasonalRuleGroupBody):  Example: {'title': 'Christmas week', 'color': 0,
            'pricingRules': [{'ruleType': 'SEASONAL_ADJUSTMENT', 'priceChange': 20, 'priceChangeType':
            'PERCENT'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplaceSeasonalRuleGroupResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
account=account,
pricing_model=pricing_model,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReplaceSeasonalRuleGroupBody,
    account: str | Unset = UNSET,
    pricing_model: ReplaceSeasonalRuleGroupPricingModel | Unset = ReplaceSeasonalRuleGroupPricingModel.STANDARD,

) -> Error | ReplaceSeasonalRuleGroupResponse200 | None:
    """ Replace a seasonal rule group

     Change the rule group: only the fields you send (`title`, `color`, `pricingRules`) change. Airbnb
    replaces a group whole, so Repull reads the group from Airbnb first and sends everything else it
    holds unchanged — availability rules set on the group in Airbnb (minimum and maximum nights, closed
    for check-in or check-out) are kept. `pricingRules`, when sent, replaces the group's pricing rules
    as a list. The change applies on every listing and date the group is applied to. An empty body is
    `422`. If Airbnb's copy of the group cannot be read, nothing is changed (`502 airbnb_error`). Live:
    read from and written to Airbnb, nothing stored in Repull. Airbnb recommends at most 366 groups and
    3,000 rules per host. Creating and changing groups needs Airbnb to have enabled the seasonal-rules
    feature for the integration; until it has, writes answer `403 airbnb_feature_not_enabled` (reads
    work).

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
        id (str):
        account (str | Unset):  Example: airbnb:11122233.
        pricing_model (ReplaceSeasonalRuleGroupPricingModel | Unset):  Default:
            ReplaceSeasonalRuleGroupPricingModel.STANDARD.
        body (ReplaceSeasonalRuleGroupBody):  Example: {'title': 'Christmas week', 'color': 0,
            'pricingRules': [{'ruleType': 'SEASONAL_ADJUSTMENT', 'priceChange': 20, 'priceChangeType':
            'PERCENT'}]}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplaceSeasonalRuleGroupResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
account=account,
pricing_model=pricing_model,

    )).parsed
