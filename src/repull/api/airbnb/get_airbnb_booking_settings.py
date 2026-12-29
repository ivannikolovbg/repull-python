from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_airbnb_booking_settings_response_200 import GetAirbnbBookingSettingsResponse200
from typing import cast



def _get_kwargs(
    id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/channels/airbnb/listings/{id}/booking-settings".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetAirbnbBookingSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAirbnbBookingSettingsResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetAirbnbBookingSettingsResponse200]:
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

) -> Response[Error | GetAirbnbBookingSettingsResponse200]:
    """ Get Airbnb booking settings

     Read how an Airbnb listing takes bookings and what happens when a guest cancels: booking mode,
    Instant Book state, the good-track-record requirement, check-in/check-out times, advance notice,
    preparation time, booking window, the short-stay and long-stay cancellation policies with the
    policies Airbnb lets the listing use (`cancellation.eligiblePolicies`), the non-refundable option,
    and the guest controls (children, infants, pets, smoking, events).

    **Cancellation policies by Airbnb id.** `cancellation.shortStayPolicyId` is Airbnb's id
    (`CANCEL_FIRM_14`) and `shortStayPolicy` Repull's short name for it. Airbnb's Limited is `limited`
    (CANCEL_FIRM_14) and its Firm is `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD).

    **This is Repull's stored copy, not a live call to Airbnb.** Values come from the local Airbnb
    mirror that the sync workers fill, so the response always carries `dataFreshness` — check
    `dataFreshness.stale` (and `dataFreshness.accounts[]` when the workspace has several Airbnb
    accounts) before treating a value as current.

    **Not exposed by Airbnb.** The pre-reservation message and automatic stay extension have no field on
    Airbnb's `booking_settings` resource, so neither can be read or written here; set the pre-
    reservation message in the Airbnb host dashboard, and handle extensions through
    `/v1/channels/airbnb/alterations`. The same-day cutoff is Airbnb's advance-notice hours counted back
    from 11:59 PM on the check-in day: read it as `advanceNotice.sameDayCutoff` (e.g. `23:00`) or
    `advanceNotice.hours` (e.g. `1`), and write either one.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive — an inactive listing's data is kept, but it cannot
    be read or changed through the API until it is activated, and activating it imports anything it is
    missing, including its calendar.

    **Grouped listings (Airbnb properties).** For a listing Airbnb has grouped into a property
    (`airbnbPropertyId`), check-in/out, Instant Book and the cancellation settings (policies and the
    non-refundable option) are read live from the property — what guests actually see — and listed in
    `propertyFields`; everything else is Repull's stored copy.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbBookingSettingsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetAirbnbBookingSettingsResponse200 | None:
    """ Get Airbnb booking settings

     Read how an Airbnb listing takes bookings and what happens when a guest cancels: booking mode,
    Instant Book state, the good-track-record requirement, check-in/check-out times, advance notice,
    preparation time, booking window, the short-stay and long-stay cancellation policies with the
    policies Airbnb lets the listing use (`cancellation.eligiblePolicies`), the non-refundable option,
    and the guest controls (children, infants, pets, smoking, events).

    **Cancellation policies by Airbnb id.** `cancellation.shortStayPolicyId` is Airbnb's id
    (`CANCEL_FIRM_14`) and `shortStayPolicy` Repull's short name for it. Airbnb's Limited is `limited`
    (CANCEL_FIRM_14) and its Firm is `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD).

    **This is Repull's stored copy, not a live call to Airbnb.** Values come from the local Airbnb
    mirror that the sync workers fill, so the response always carries `dataFreshness` — check
    `dataFreshness.stale` (and `dataFreshness.accounts[]` when the workspace has several Airbnb
    accounts) before treating a value as current.

    **Not exposed by Airbnb.** The pre-reservation message and automatic stay extension have no field on
    Airbnb's `booking_settings` resource, so neither can be read or written here; set the pre-
    reservation message in the Airbnb host dashboard, and handle extensions through
    `/v1/channels/airbnb/alterations`. The same-day cutoff is Airbnb's advance-notice hours counted back
    from 11:59 PM on the check-in day: read it as `advanceNotice.sameDayCutoff` (e.g. `23:00`) or
    `advanceNotice.hours` (e.g. `1`), and write either one.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive — an inactive listing's data is kept, but it cannot
    be read or changed through the API until it is activated, and activating it imports anything it is
    missing, including its calendar.

    **Grouped listings (Airbnb properties).** For a listing Airbnb has grouped into a property
    (`airbnbPropertyId`), check-in/out, Instant Book and the cancellation settings (policies and the
    non-refundable option) are read live from the property — what guests actually see — and listed in
    `propertyFields`; everything else is Repull's stored copy.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbBookingSettingsResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetAirbnbBookingSettingsResponse200]:
    """ Get Airbnb booking settings

     Read how an Airbnb listing takes bookings and what happens when a guest cancels: booking mode,
    Instant Book state, the good-track-record requirement, check-in/check-out times, advance notice,
    preparation time, booking window, the short-stay and long-stay cancellation policies with the
    policies Airbnb lets the listing use (`cancellation.eligiblePolicies`), the non-refundable option,
    and the guest controls (children, infants, pets, smoking, events).

    **Cancellation policies by Airbnb id.** `cancellation.shortStayPolicyId` is Airbnb's id
    (`CANCEL_FIRM_14`) and `shortStayPolicy` Repull's short name for it. Airbnb's Limited is `limited`
    (CANCEL_FIRM_14) and its Firm is `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD).

    **This is Repull's stored copy, not a live call to Airbnb.** Values come from the local Airbnb
    mirror that the sync workers fill, so the response always carries `dataFreshness` — check
    `dataFreshness.stale` (and `dataFreshness.accounts[]` when the workspace has several Airbnb
    accounts) before treating a value as current.

    **Not exposed by Airbnb.** The pre-reservation message and automatic stay extension have no field on
    Airbnb's `booking_settings` resource, so neither can be read or written here; set the pre-
    reservation message in the Airbnb host dashboard, and handle extensions through
    `/v1/channels/airbnb/alterations`. The same-day cutoff is Airbnb's advance-notice hours counted back
    from 11:59 PM on the check-in day: read it as `advanceNotice.sameDayCutoff` (e.g. `23:00`) or
    `advanceNotice.hours` (e.g. `1`), and write either one.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive — an inactive listing's data is kept, but it cannot
    be read or changed through the API until it is activated, and activating it imports anything it is
    missing, including its calendar.

    **Grouped listings (Airbnb properties).** For a listing Airbnb has grouped into a property
    (`airbnbPropertyId`), check-in/out, Instant Book and the cancellation settings (policies and the
    non-refundable option) are read live from the property — what guests actually see — and listed in
    `propertyFields`; everything else is Repull's stored copy.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAirbnbBookingSettingsResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetAirbnbBookingSettingsResponse200 | None:
    """ Get Airbnb booking settings

     Read how an Airbnb listing takes bookings and what happens when a guest cancels: booking mode,
    Instant Book state, the good-track-record requirement, check-in/check-out times, advance notice,
    preparation time, booking window, the short-stay and long-stay cancellation policies with the
    policies Airbnb lets the listing use (`cancellation.eligiblePolicies`), the non-refundable option,
    and the guest controls (children, infants, pets, smoking, events).

    **Cancellation policies by Airbnb id.** `cancellation.shortStayPolicyId` is Airbnb's id
    (`CANCEL_FIRM_14`) and `shortStayPolicy` Repull's short name for it. Airbnb's Limited is `limited`
    (CANCEL_FIRM_14) and its Firm is `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD).

    **This is Repull's stored copy, not a live call to Airbnb.** Values come from the local Airbnb
    mirror that the sync workers fill, so the response always carries `dataFreshness` — check
    `dataFreshness.stale` (and `dataFreshness.accounts[]` when the workspace has several Airbnb
    accounts) before treating a value as current.

    **Not exposed by Airbnb.** The pre-reservation message and automatic stay extension have no field on
    Airbnb's `booking_settings` resource, so neither can be read or written here; set the pre-
    reservation message in the Airbnb host dashboard, and handle extensions through
    `/v1/channels/airbnb/alterations`. The same-day cutoff is Airbnb's advance-notice hours counted back
    from 11:59 PM on the check-in day: read it as `advanceNotice.sameDayCutoff` (e.g. `23:00`) or
    `advanceNotice.hours` (e.g. `1`), and write either one.

    Returns `404` when the listing has no Airbnb connection in this workspace, and `403
    listing_inactive` when the listing is inactive — an inactive listing's data is kept, but it cannot
    be read or changed through the API until it is activated, and activating it imports anything it is
    missing, including its calendar.

    **Grouped listings (Airbnb properties).** For a listing Airbnb has grouped into a property
    (`airbnbPropertyId`), check-in/out, Instant Book and the cancellation settings (policies and the
    non-refundable option) are read live from the property — what guests actually see — and listed in
    `propertyFields`; everything else is Repull's stored copy.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAirbnbBookingSettingsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
