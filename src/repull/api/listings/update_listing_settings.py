from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_listing_settings_body import UpdateListingSettingsBody
from ...models.update_listing_settings_response_200 import UpdateListingSettingsResponse200
from ...models.update_listing_settings_response_422 import UpdateListingSettingsResponse422
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: UpdateListingSettingsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/listings/{id}/settings".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422 | None:
    if response.status_code == 200:
        response_200 = UpdateListingSettingsResponse200.from_dict(response.json())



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
        response_422 = UpdateListingSettingsResponse422.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422]:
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
    body: UpdateListingSettingsBody,

) -> Response[Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422]:
    r""" Update a listing's booking settings

     Change any of a listing's booking settings on its channels **without publishing the listing**:
    nothing else is sent — no title, description, photos, amenities, rooms or rate plans.

    **Unified, with per-channel overrides.** A top-level setting goes to every connected channel that
    has it. `channels.<channel>.<setting>` sets it for one channel and wins over the top-level value
    there. Example: `{\"advanceNotice\": {\"hours\": 48}, \"channels\": {\"booking\":
    {\"advanceNotice\": {\"hours\": 24}}}}` gives Airbnb 48 hours and Booking.com 24.

    **Each channel gets only what you sent, right away, through its own narrow call:**
    - **Booking.com** — `advanceNotice` is the minimum advance reservation and `bookingWindow` the
    maximum. They are saved as the listing's Booking.com values (the same ones `PUT
    /v1/listings/{id}/content` sets with `policies.booking.advanceBooking`) and pushed to every
    Booking.com room the listing is sold under, night by night, each night keeping its own open or
    closed status. `null` in `channels.booking` removes the Booking.com value so the channel follows the
    listing again.
    - **Airbnb** — Instant Book and check-in/out go to Airbnb's booking settings; advance notice,
    preparation time and booking window to its stay rules, merged onto what Airbnb holds so the other
    rules (minimum and maximum nights) are kept. Same write as `PUT
    /v1/channels/airbnb/listings/{id}/booking-settings`.
    - **Expedia** — `checkIn` and `checkOut` go to Partner Central as the property's check-in and check-
    out times (hours of the day; `FLEXIBLE` is refused). They are the property's: every listing mapped
    to a unit of it shares them, and `detail` names the property, the room type and `unitListingIds`.
    The write waits up to 2 minutes for Partner Central; when it is still working the fields are
    rejected with `expedia_pending` and `detail.jobId` to poll (`GET
    /v1/channels/expedia/jobs/{jobId}`). Expedia keeps the booking window and advance notice on each
    rate plan (`advanceBooking` on `PUT /v1/channels/expedia/listings/{id}/rates/{ratePlanId}`), so
    `advanceNotice`, `bookingWindow`, `instantBook` and `preparationTime` are rejected for Expedia with
    where to change them.
    - **Same-day booking cut-off** (`sameDayCutoff`, e.g. `{\"sameDayCutoff\": {\"time\": \"20:00\"}}` —
    no same-day bookings after 8 PM): Expedia gets Partner Central's same-day booking cut-off (any
    minute; `next_day` for times after midnight). Airbnb gets it as its advance notice (`20:00` = 4
    hours) and Booking.com as its minimum advance reservation (`4H`), both counted back from midnight
    ending the check-in day, so they take whole hours. On those two it is the same setting as
    `advanceNotice`: send one of the two per channel. It replaces whatever notice they hold, also a
    longer one (48 hours becomes 4). On Booking.com one minimum advance reservation goes to every rate
    plan sold on the room, replacing per-rate values. On Expedia, check-in/out and the cut-off are two
    Partner Central calls: each field reports its own result, and a cut-off after a failed check-in/out
    call is rejected as `not_sent`.
    - **Vrbo** — not changed here yet; each setting is reported as rejected with the endpoint to use
    (`/v1/channels/vrbo/listings/{id}/booking-settings`).

    **Nothing is dropped silently.** A setting a channel does not have (Instant Book or preparation time
    on Booking.com), or a value it cannot hold (36 hours of advance notice on Airbnb, more than 360 days
    on Booking.com), is listed under `channels.<channel>.rejected` with the reason and a `fix`, and the
    other settings and channels still apply. The answer is `200` when anything was applied, with
    `status` per channel (`applied`, `partially_applied`, `rejected`); when nothing was applied it is
    `422 settings_not_applied` with the same `channels` detail.

    Top-level `advanceNotice`, `bookingWindow` and `preparationTime` also update the listing's own
    values (`listing.updated`) when every connected channel that has the setting took them, so a later
    publish sends the same values. An Airbnb stay rule always updates them: a publish sends the
    listing's values to Airbnb.

    Returns `403 listing_inactive` when the listing is inactive, `404` when it is not in this workspace.

    Args:
        id (str):
        body (UpdateListingSettingsBody): A partial change: a setting you do not send is left as
            it is. Top-level settings go to every connected channel that has them;
            `channels.<channel>` sets them for one channel. Unknown fields are refused with `422`.
            Example: {'advanceNotice': {'hours': 24}, 'channels': {'booking': {'bookingWindow':
            {'days': 360}}}}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422]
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
    body: UpdateListingSettingsBody,

) -> Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422 | None:
    r""" Update a listing's booking settings

     Change any of a listing's booking settings on its channels **without publishing the listing**:
    nothing else is sent — no title, description, photos, amenities, rooms or rate plans.

    **Unified, with per-channel overrides.** A top-level setting goes to every connected channel that
    has it. `channels.<channel>.<setting>` sets it for one channel and wins over the top-level value
    there. Example: `{\"advanceNotice\": {\"hours\": 48}, \"channels\": {\"booking\":
    {\"advanceNotice\": {\"hours\": 24}}}}` gives Airbnb 48 hours and Booking.com 24.

    **Each channel gets only what you sent, right away, through its own narrow call:**
    - **Booking.com** — `advanceNotice` is the minimum advance reservation and `bookingWindow` the
    maximum. They are saved as the listing's Booking.com values (the same ones `PUT
    /v1/listings/{id}/content` sets with `policies.booking.advanceBooking`) and pushed to every
    Booking.com room the listing is sold under, night by night, each night keeping its own open or
    closed status. `null` in `channels.booking` removes the Booking.com value so the channel follows the
    listing again.
    - **Airbnb** — Instant Book and check-in/out go to Airbnb's booking settings; advance notice,
    preparation time and booking window to its stay rules, merged onto what Airbnb holds so the other
    rules (minimum and maximum nights) are kept. Same write as `PUT
    /v1/channels/airbnb/listings/{id}/booking-settings`.
    - **Expedia** — `checkIn` and `checkOut` go to Partner Central as the property's check-in and check-
    out times (hours of the day; `FLEXIBLE` is refused). They are the property's: every listing mapped
    to a unit of it shares them, and `detail` names the property, the room type and `unitListingIds`.
    The write waits up to 2 minutes for Partner Central; when it is still working the fields are
    rejected with `expedia_pending` and `detail.jobId` to poll (`GET
    /v1/channels/expedia/jobs/{jobId}`). Expedia keeps the booking window and advance notice on each
    rate plan (`advanceBooking` on `PUT /v1/channels/expedia/listings/{id}/rates/{ratePlanId}`), so
    `advanceNotice`, `bookingWindow`, `instantBook` and `preparationTime` are rejected for Expedia with
    where to change them.
    - **Same-day booking cut-off** (`sameDayCutoff`, e.g. `{\"sameDayCutoff\": {\"time\": \"20:00\"}}` —
    no same-day bookings after 8 PM): Expedia gets Partner Central's same-day booking cut-off (any
    minute; `next_day` for times after midnight). Airbnb gets it as its advance notice (`20:00` = 4
    hours) and Booking.com as its minimum advance reservation (`4H`), both counted back from midnight
    ending the check-in day, so they take whole hours. On those two it is the same setting as
    `advanceNotice`: send one of the two per channel. It replaces whatever notice they hold, also a
    longer one (48 hours becomes 4). On Booking.com one minimum advance reservation goes to every rate
    plan sold on the room, replacing per-rate values. On Expedia, check-in/out and the cut-off are two
    Partner Central calls: each field reports its own result, and a cut-off after a failed check-in/out
    call is rejected as `not_sent`.
    - **Vrbo** — not changed here yet; each setting is reported as rejected with the endpoint to use
    (`/v1/channels/vrbo/listings/{id}/booking-settings`).

    **Nothing is dropped silently.** A setting a channel does not have (Instant Book or preparation time
    on Booking.com), or a value it cannot hold (36 hours of advance notice on Airbnb, more than 360 days
    on Booking.com), is listed under `channels.<channel>.rejected` with the reason and a `fix`, and the
    other settings and channels still apply. The answer is `200` when anything was applied, with
    `status` per channel (`applied`, `partially_applied`, `rejected`); when nothing was applied it is
    `422 settings_not_applied` with the same `channels` detail.

    Top-level `advanceNotice`, `bookingWindow` and `preparationTime` also update the listing's own
    values (`listing.updated`) when every connected channel that has the setting took them, so a later
    publish sends the same values. An Airbnb stay rule always updates them: a publish sends the
    listing's values to Airbnb.

    Returns `403 listing_inactive` when the listing is inactive, `404` when it is not in this workspace.

    Args:
        id (str):
        body (UpdateListingSettingsBody): A partial change: a setting you do not send is left as
            it is. Top-level settings go to every connected channel that has them;
            `channels.<channel>` sets them for one channel. Unknown fields are refused with `422`.
            Example: {'advanceNotice': {'hours': 24}, 'channels': {'booking': {'bookingWindow':
            {'days': 360}}}}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422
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
    body: UpdateListingSettingsBody,

) -> Response[Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422]:
    r""" Update a listing's booking settings

     Change any of a listing's booking settings on its channels **without publishing the listing**:
    nothing else is sent — no title, description, photos, amenities, rooms or rate plans.

    **Unified, with per-channel overrides.** A top-level setting goes to every connected channel that
    has it. `channels.<channel>.<setting>` sets it for one channel and wins over the top-level value
    there. Example: `{\"advanceNotice\": {\"hours\": 48}, \"channels\": {\"booking\":
    {\"advanceNotice\": {\"hours\": 24}}}}` gives Airbnb 48 hours and Booking.com 24.

    **Each channel gets only what you sent, right away, through its own narrow call:**
    - **Booking.com** — `advanceNotice` is the minimum advance reservation and `bookingWindow` the
    maximum. They are saved as the listing's Booking.com values (the same ones `PUT
    /v1/listings/{id}/content` sets with `policies.booking.advanceBooking`) and pushed to every
    Booking.com room the listing is sold under, night by night, each night keeping its own open or
    closed status. `null` in `channels.booking` removes the Booking.com value so the channel follows the
    listing again.
    - **Airbnb** — Instant Book and check-in/out go to Airbnb's booking settings; advance notice,
    preparation time and booking window to its stay rules, merged onto what Airbnb holds so the other
    rules (minimum and maximum nights) are kept. Same write as `PUT
    /v1/channels/airbnb/listings/{id}/booking-settings`.
    - **Expedia** — `checkIn` and `checkOut` go to Partner Central as the property's check-in and check-
    out times (hours of the day; `FLEXIBLE` is refused). They are the property's: every listing mapped
    to a unit of it shares them, and `detail` names the property, the room type and `unitListingIds`.
    The write waits up to 2 minutes for Partner Central; when it is still working the fields are
    rejected with `expedia_pending` and `detail.jobId` to poll (`GET
    /v1/channels/expedia/jobs/{jobId}`). Expedia keeps the booking window and advance notice on each
    rate plan (`advanceBooking` on `PUT /v1/channels/expedia/listings/{id}/rates/{ratePlanId}`), so
    `advanceNotice`, `bookingWindow`, `instantBook` and `preparationTime` are rejected for Expedia with
    where to change them.
    - **Same-day booking cut-off** (`sameDayCutoff`, e.g. `{\"sameDayCutoff\": {\"time\": \"20:00\"}}` —
    no same-day bookings after 8 PM): Expedia gets Partner Central's same-day booking cut-off (any
    minute; `next_day` for times after midnight). Airbnb gets it as its advance notice (`20:00` = 4
    hours) and Booking.com as its minimum advance reservation (`4H`), both counted back from midnight
    ending the check-in day, so they take whole hours. On those two it is the same setting as
    `advanceNotice`: send one of the two per channel. It replaces whatever notice they hold, also a
    longer one (48 hours becomes 4). On Booking.com one minimum advance reservation goes to every rate
    plan sold on the room, replacing per-rate values. On Expedia, check-in/out and the cut-off are two
    Partner Central calls: each field reports its own result, and a cut-off after a failed check-in/out
    call is rejected as `not_sent`.
    - **Vrbo** — not changed here yet; each setting is reported as rejected with the endpoint to use
    (`/v1/channels/vrbo/listings/{id}/booking-settings`).

    **Nothing is dropped silently.** A setting a channel does not have (Instant Book or preparation time
    on Booking.com), or a value it cannot hold (36 hours of advance notice on Airbnb, more than 360 days
    on Booking.com), is listed under `channels.<channel>.rejected` with the reason and a `fix`, and the
    other settings and channels still apply. The answer is `200` when anything was applied, with
    `status` per channel (`applied`, `partially_applied`, `rejected`); when nothing was applied it is
    `422 settings_not_applied` with the same `channels` detail.

    Top-level `advanceNotice`, `bookingWindow` and `preparationTime` also update the listing's own
    values (`listing.updated`) when every connected channel that has the setting took them, so a later
    publish sends the same values. An Airbnb stay rule always updates them: a publish sends the
    listing's values to Airbnb.

    Returns `403 listing_inactive` when the listing is inactive, `404` when it is not in this workspace.

    Args:
        id (str):
        body (UpdateListingSettingsBody): A partial change: a setting you do not send is left as
            it is. Top-level settings go to every connected channel that has them;
            `channels.<channel>` sets them for one channel. Unknown fields are refused with `422`.
            Example: {'advanceNotice': {'hours': 24}, 'channels': {'booking': {'bookingWindow':
            {'days': 360}}}}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422]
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
    body: UpdateListingSettingsBody,

) -> Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422 | None:
    r""" Update a listing's booking settings

     Change any of a listing's booking settings on its channels **without publishing the listing**:
    nothing else is sent — no title, description, photos, amenities, rooms or rate plans.

    **Unified, with per-channel overrides.** A top-level setting goes to every connected channel that
    has it. `channels.<channel>.<setting>` sets it for one channel and wins over the top-level value
    there. Example: `{\"advanceNotice\": {\"hours\": 48}, \"channels\": {\"booking\":
    {\"advanceNotice\": {\"hours\": 24}}}}` gives Airbnb 48 hours and Booking.com 24.

    **Each channel gets only what you sent, right away, through its own narrow call:**
    - **Booking.com** — `advanceNotice` is the minimum advance reservation and `bookingWindow` the
    maximum. They are saved as the listing's Booking.com values (the same ones `PUT
    /v1/listings/{id}/content` sets with `policies.booking.advanceBooking`) and pushed to every
    Booking.com room the listing is sold under, night by night, each night keeping its own open or
    closed status. `null` in `channels.booking` removes the Booking.com value so the channel follows the
    listing again.
    - **Airbnb** — Instant Book and check-in/out go to Airbnb's booking settings; advance notice,
    preparation time and booking window to its stay rules, merged onto what Airbnb holds so the other
    rules (minimum and maximum nights) are kept. Same write as `PUT
    /v1/channels/airbnb/listings/{id}/booking-settings`.
    - **Expedia** — `checkIn` and `checkOut` go to Partner Central as the property's check-in and check-
    out times (hours of the day; `FLEXIBLE` is refused). They are the property's: every listing mapped
    to a unit of it shares them, and `detail` names the property, the room type and `unitListingIds`.
    The write waits up to 2 minutes for Partner Central; when it is still working the fields are
    rejected with `expedia_pending` and `detail.jobId` to poll (`GET
    /v1/channels/expedia/jobs/{jobId}`). Expedia keeps the booking window and advance notice on each
    rate plan (`advanceBooking` on `PUT /v1/channels/expedia/listings/{id}/rates/{ratePlanId}`), so
    `advanceNotice`, `bookingWindow`, `instantBook` and `preparationTime` are rejected for Expedia with
    where to change them.
    - **Same-day booking cut-off** (`sameDayCutoff`, e.g. `{\"sameDayCutoff\": {\"time\": \"20:00\"}}` —
    no same-day bookings after 8 PM): Expedia gets Partner Central's same-day booking cut-off (any
    minute; `next_day` for times after midnight). Airbnb gets it as its advance notice (`20:00` = 4
    hours) and Booking.com as its minimum advance reservation (`4H`), both counted back from midnight
    ending the check-in day, so they take whole hours. On those two it is the same setting as
    `advanceNotice`: send one of the two per channel. It replaces whatever notice they hold, also a
    longer one (48 hours becomes 4). On Booking.com one minimum advance reservation goes to every rate
    plan sold on the room, replacing per-rate values. On Expedia, check-in/out and the cut-off are two
    Partner Central calls: each field reports its own result, and a cut-off after a failed check-in/out
    call is rejected as `not_sent`.
    - **Vrbo** — not changed here yet; each setting is reported as rejected with the endpoint to use
    (`/v1/channels/vrbo/listings/{id}/booking-settings`).

    **Nothing is dropped silently.** A setting a channel does not have (Instant Book or preparation time
    on Booking.com), or a value it cannot hold (36 hours of advance notice on Airbnb, more than 360 days
    on Booking.com), is listed under `channels.<channel>.rejected` with the reason and a `fix`, and the
    other settings and channels still apply. The answer is `200` when anything was applied, with
    `status` per channel (`applied`, `partially_applied`, `rejected`); when nothing was applied it is
    `422 settings_not_applied` with the same `channels` detail.

    Top-level `advanceNotice`, `bookingWindow` and `preparationTime` also update the listing's own
    values (`listing.updated`) when every connected channel that has the setting took them, so a later
    publish sends the same values. An Airbnb stay rule always updates them: a publish sends the
    listing's values to Airbnb.

    Returns `403 listing_inactive` when the listing is inactive, `404` when it is not in this workspace.

    Args:
        id (str):
        body (UpdateListingSettingsBody): A partial change: a setting you do not send is left as
            it is. Top-level settings go to every connected channel that has them;
            `channels.<channel>` sets them for one channel. Unknown fields are refused with `422`.
            Example: {'advanceNotice': {'hours': 24}, 'channels': {'booking': {'bookingWindow':
            {'days': 360}}}}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateListingSettingsResponse200 | UpdateListingSettingsResponse422
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
