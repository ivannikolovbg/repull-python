from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_airbnb_house_rules_listing_wide_rules import UpdateAirbnbHouseRulesListingWideRules
from ...models.update_airbnb_house_rules_response_200_type_0 import UpdateAirbnbHouseRulesResponse200Type0
from ...models.update_airbnb_house_rules_response_200_type_1 import UpdateAirbnbHouseRulesResponse200Type1
from ...models.update_airbnb_house_rules_written_rules_for_one_language import UpdateAirbnbHouseRulesWrittenRulesForOneLanguage
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: UpdateAirbnbHouseRulesListingWideRules | UpdateAirbnbHouseRulesWrittenRulesForOneLanguage,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/channels/airbnb/listings/{id}/house-rules".format(id=quote(str(id), safe=""),),
    }

    
    if isinstance(body, UpdateAirbnbHouseRulesListingWideRules):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()



    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1 | None:
    if response.status_code == 200:
        def _parse_response_200(data: object) -> UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = UpdateAirbnbHouseRulesResponse200Type0.from_dict(data)



                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_1 = UpdateAirbnbHouseRulesResponse200Type1.from_dict(data)



            return response_200_type_1

        response_200 = _parse_response_200(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1]:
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
    body: UpdateAirbnbHouseRulesListingWideRules | UpdateAirbnbHouseRulesWrittenRulesForOneLanguage,

) -> Response[Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1]:
    r""" Update Airbnb house rules

     Two kinds of write, one per request:

    **Listing-wide rules** — any of `requestsDuringStay` (the house rules as one text), `localRules` (`{
    types, description }`, types `HOMEOWNERS_ASSOCIATION` / `LOCAL_GOVERNMENT`; rules that carry fines
    go here) and `quietHours` (`{ start, end }`, whole hours, one window that may not overlap
    9:00–17:00). Written to the listing on Airbnb; the answer is what Airbnb holds after the write, read
    back. Send only the fields to change; a field you leave out keeps its value. `null` (or `\"\"` for
    text) removes a field — Repull sends Airbnb the value that clears it.

    Airbnb allows 300 writes per minute that change the requests during the stay or before checkout,
    shared by every app user. Over it Airbnb rejects the **whole** update — no field in it is saved.
    Repull retries with backoff first; if it still fails you get `429 airbnb_rate_limited` saying so,
    and the same request can be sent again.

    Airbnb reviews the requests text after saving it and never blocks the save: `contentReview` shows
    the result (webhook `listing.content_review.status_changed`).

    **Written rules for one language** — `{ locale, houseRules }`, the same write as `PUT
    …/descriptions` `{ locale, description: { house_rules } }`, with the same answer (`written`,
    `blockedFields`).

    On Airbnb the check-in and check-out times are booking settings: set them with `PUT …/booking-
    settings`. Whether children, infants, pets, smoking and events are allowed is set with `PUT
    …/booking-settings` and `guestControls` (e.g. `{\"guestControls\": {\"allowsPets\": true}}`);
    sending `pets` & co. here is a `422` that says so.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbHouseRulesListingWideRules |
            UpdateAirbnbHouseRulesWrittenRulesForOneLanguage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1]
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
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAirbnbHouseRulesListingWideRules | UpdateAirbnbHouseRulesWrittenRulesForOneLanguage,

) -> Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1 | None:
    r""" Update Airbnb house rules

     Two kinds of write, one per request:

    **Listing-wide rules** — any of `requestsDuringStay` (the house rules as one text), `localRules` (`{
    types, description }`, types `HOMEOWNERS_ASSOCIATION` / `LOCAL_GOVERNMENT`; rules that carry fines
    go here) and `quietHours` (`{ start, end }`, whole hours, one window that may not overlap
    9:00–17:00). Written to the listing on Airbnb; the answer is what Airbnb holds after the write, read
    back. Send only the fields to change; a field you leave out keeps its value. `null` (or `\"\"` for
    text) removes a field — Repull sends Airbnb the value that clears it.

    Airbnb allows 300 writes per minute that change the requests during the stay or before checkout,
    shared by every app user. Over it Airbnb rejects the **whole** update — no field in it is saved.
    Repull retries with backoff first; if it still fails you get `429 airbnb_rate_limited` saying so,
    and the same request can be sent again.

    Airbnb reviews the requests text after saving it and never blocks the save: `contentReview` shows
    the result (webhook `listing.content_review.status_changed`).

    **Written rules for one language** — `{ locale, houseRules }`, the same write as `PUT
    …/descriptions` `{ locale, description: { house_rules } }`, with the same answer (`written`,
    `blockedFields`).

    On Airbnb the check-in and check-out times are booking settings: set them with `PUT …/booking-
    settings`. Whether children, infants, pets, smoking and events are allowed is set with `PUT
    …/booking-settings` and `guestControls` (e.g. `{\"guestControls\": {\"allowsPets\": true}}`);
    sending `pets` & co. here is a `422` that says so.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbHouseRulesListingWideRules |
            UpdateAirbnbHouseRulesWrittenRulesForOneLanguage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAirbnbHouseRulesListingWideRules | UpdateAirbnbHouseRulesWrittenRulesForOneLanguage,

) -> Response[Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1]:
    r""" Update Airbnb house rules

     Two kinds of write, one per request:

    **Listing-wide rules** — any of `requestsDuringStay` (the house rules as one text), `localRules` (`{
    types, description }`, types `HOMEOWNERS_ASSOCIATION` / `LOCAL_GOVERNMENT`; rules that carry fines
    go here) and `quietHours` (`{ start, end }`, whole hours, one window that may not overlap
    9:00–17:00). Written to the listing on Airbnb; the answer is what Airbnb holds after the write, read
    back. Send only the fields to change; a field you leave out keeps its value. `null` (or `\"\"` for
    text) removes a field — Repull sends Airbnb the value that clears it.

    Airbnb allows 300 writes per minute that change the requests during the stay or before checkout,
    shared by every app user. Over it Airbnb rejects the **whole** update — no field in it is saved.
    Repull retries with backoff first; if it still fails you get `429 airbnb_rate_limited` saying so,
    and the same request can be sent again.

    Airbnb reviews the requests text after saving it and never blocks the save: `contentReview` shows
    the result (webhook `listing.content_review.status_changed`).

    **Written rules for one language** — `{ locale, houseRules }`, the same write as `PUT
    …/descriptions` `{ locale, description: { house_rules } }`, with the same answer (`written`,
    `blockedFields`).

    On Airbnb the check-in and check-out times are booking settings: set them with `PUT …/booking-
    settings`. Whether children, infants, pets, smoking and events are allowed is set with `PUT
    …/booking-settings` and `guestControls` (e.g. `{\"guestControls\": {\"allowsPets\": true}}`);
    sending `pets` & co. here is a `422` that says so.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbHouseRulesListingWideRules |
            UpdateAirbnbHouseRulesWrittenRulesForOneLanguage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1]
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
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAirbnbHouseRulesListingWideRules | UpdateAirbnbHouseRulesWrittenRulesForOneLanguage,

) -> Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1 | None:
    r""" Update Airbnb house rules

     Two kinds of write, one per request:

    **Listing-wide rules** — any of `requestsDuringStay` (the house rules as one text), `localRules` (`{
    types, description }`, types `HOMEOWNERS_ASSOCIATION` / `LOCAL_GOVERNMENT`; rules that carry fines
    go here) and `quietHours` (`{ start, end }`, whole hours, one window that may not overlap
    9:00–17:00). Written to the listing on Airbnb; the answer is what Airbnb holds after the write, read
    back. Send only the fields to change; a field you leave out keeps its value. `null` (or `\"\"` for
    text) removes a field — Repull sends Airbnb the value that clears it.

    Airbnb allows 300 writes per minute that change the requests during the stay or before checkout,
    shared by every app user. Over it Airbnb rejects the **whole** update — no field in it is saved.
    Repull retries with backoff first; if it still fails you get `429 airbnb_rate_limited` saying so,
    and the same request can be sent again.

    Airbnb reviews the requests text after saving it and never blocks the save: `contentReview` shows
    the result (webhook `listing.content_review.status_changed`).

    **Written rules for one language** — `{ locale, houseRules }`, the same write as `PUT
    …/descriptions` `{ locale, description: { house_rules } }`, with the same answer (`written`,
    `blockedFields`).

    On Airbnb the check-in and check-out times are booking settings: set them with `PUT …/booking-
    settings`. Whether children, infants, pets, smoking and events are allowed is set with `PUT
    …/booking-settings` and `guestControls` (e.g. `{\"guestControls\": {\"allowsPets\": true}}`);
    sending `pets` & co. here is a `422` that says so.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive.

    Args:
        id (str):
        body (UpdateAirbnbHouseRulesListingWideRules |
            UpdateAirbnbHouseRulesWrittenRulesForOneLanguage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAirbnbHouseRulesResponse200Type0 | UpdateAirbnbHouseRulesResponse200Type1
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
