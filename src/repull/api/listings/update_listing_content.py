from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.listing_content_update_request import ListingContentUpdateRequest
from ...models.listing_content_update_response import ListingContentUpdateResponse
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ListingContentUpdateRequest,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/listings/{id}/content".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListingContentUpdateResponse | None:
    if response.status_code == 200:
        response_200 = ListingContentUpdateResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListingContentUpdateResponse]:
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
    body: ListingContentUpdateRequest,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ListingContentUpdateResponse]:
    r""" Update canonical listing content

     Write your PMS's canonical listing content — title, description, amenities, address, occupancy, and
    policies — into a Repull listing, making it the source of truth. This is the flagship \"the PMS owns
    listing content, Repull distributes it\" enabler.

    **Listings managed in a connected PMS** (Guesty, Hostaway, …): the PMS owns their content, so title,
    descriptions, check-in/out times, capacity, amenities, house rules, address and added photos are
    written to the PMS first; Repull keeps only what it accepted (refused sections are in `deferred`,
    its per-section outcome in `pms`). A section that PMS cannot write returns `422
    pms_write_unsupported` naming it when nothing was applied (or is listed in `deferred` when other
    sections were); `GET /v1/listings/{id}` → `capabilities.pms.listings` says which sections it takes.
    A PMS whose connector writes no listing content at all (Mews, Cloudbeds, Lodgify, …) keeps today's
    behaviour: the content is written to Repull only. Send photos with `photosMode: \"append\"` —
    replacing a PMS listing's photo set needs the PMS's own photo ids. A revoked PMS connection is `403
    connection_reauth_required`.

    **Partial update:** every field is optional. Only the fields you send are written; absent fields are
    left untouched. `amenities` is a FULL replacement of the amenity set (omit to leave untouched, send
    `[]` to clear).

    **Everything a publish sends is settable here:** besides title, descriptions, amenities, address,
    occupancy, rooms, rates and policies, that includes the other description sections (`space`,
    `guestAccess`, `interactionWithGuests`, `neighborhoodOverview`, `transit`, `notes`), WiFi, house
    manual and directions (`details`), floor area, year built and floors (`details`), max stay, booking
    window, preparation time and advance notice (`stayRules`), pet fee and damage deposit (`policies`),
    last-minute and early-bird discounts (`pricing`), the check-in guide (`checkinGuide`), permit
    numbers (`permits`) and whether the listing's fees are copied to Booking.com
    (`policies.booking.copyFees`). A wrong value is refused with `422 invalid_params` naming the field,
    and nothing is written.

    **Multilingual:** send `locale` to say which language this copy is in (`it`, `pt-BR`, …). Canonical
    content is stored per locale, so each language keeps its own row instead of overwriting the English
    one. Omit it for English.

    **Local write only — NOT a channel publish.** This mutates Repull's own copy of the content. It does
    NOT push to Airbnb, Booking.com or Vrbo; it marks the channels dirty so a later publish knows what
    changed. Distribution stays a separate explicit step: `POST /v1/listings/{id}/publish/airbnb`,
    `/publish/booking` or `/publish/vrbo` (each creates the listing on the channel, or updates the one
    already there). To change one channel only, use its own endpoints
    (`/v1/channels/airbnb/listings/{id}/…`, `/v1/channels/vrbo/listings/{id}/…`).

    **Photos:** `photos` is a list of hosted image URLs (or structured refs) saved to the listing in
    order: a full replacement by default, or added after the existing ones with `photosMode:
    \"append\"`. A publish sends them to the channels. An array with no valid http(s) URL is reported in
    `deferred` and the existing photos are left alone. A photo ref can put the photo in one of the
    listing's rooms (`roomId`, a `rooms[].id`) and tag it (`tags`, channel-neutral: `exterior`,
    `bedroom`, `view`, …); a publish maps both to each channel — the Airbnb photo tour, Booking.com
    photo tags, Expedia property vs room type — and lists what a channel cannot take in its `warnings`.
    See https://repull.dev/docs/create-a-listing#photo-rooms-tags.

    Cross-tenant access (a listing that belongs to a different workspace) returns 404 — never 403. This
    endpoint is served even when the account is over the plan-listings cap, since editing content on a
    listing you already own never grows the portfolio.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Airbnb properties.** For a listing Airbnb has grouped into a property (`airbnbPropertyId`),
    `appliedTo.property` names the changed sections Airbnb holds at the property level (`address`,
    `checkInOut`, `policies`): on Airbnb they are the same for every room of the property. `property` is
    `[]` for any other listing.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        body (ListingContentUpdateRequest): Canonical PMS-owned listing content. Every field is
            optional — this is a partial update, only the fields you send are written; absent fields
            are left untouched. This is a LOCAL write only: it does NOT push to Airbnb/Booking.com.
            Distribution is a separate explicit publish step. `photos` are ingested by URL and
            attached to the listing in order (full-replace by default, or append via `photosMode`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListingContentUpdateResponse]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ListingContentUpdateRequest,
    idempotency_key: str | Unset = UNSET,

) -> Error | ListingContentUpdateResponse | None:
    r""" Update canonical listing content

     Write your PMS's canonical listing content — title, description, amenities, address, occupancy, and
    policies — into a Repull listing, making it the source of truth. This is the flagship \"the PMS owns
    listing content, Repull distributes it\" enabler.

    **Listings managed in a connected PMS** (Guesty, Hostaway, …): the PMS owns their content, so title,
    descriptions, check-in/out times, capacity, amenities, house rules, address and added photos are
    written to the PMS first; Repull keeps only what it accepted (refused sections are in `deferred`,
    its per-section outcome in `pms`). A section that PMS cannot write returns `422
    pms_write_unsupported` naming it when nothing was applied (or is listed in `deferred` when other
    sections were); `GET /v1/listings/{id}` → `capabilities.pms.listings` says which sections it takes.
    A PMS whose connector writes no listing content at all (Mews, Cloudbeds, Lodgify, …) keeps today's
    behaviour: the content is written to Repull only. Send photos with `photosMode: \"append\"` —
    replacing a PMS listing's photo set needs the PMS's own photo ids. A revoked PMS connection is `403
    connection_reauth_required`.

    **Partial update:** every field is optional. Only the fields you send are written; absent fields are
    left untouched. `amenities` is a FULL replacement of the amenity set (omit to leave untouched, send
    `[]` to clear).

    **Everything a publish sends is settable here:** besides title, descriptions, amenities, address,
    occupancy, rooms, rates and policies, that includes the other description sections (`space`,
    `guestAccess`, `interactionWithGuests`, `neighborhoodOverview`, `transit`, `notes`), WiFi, house
    manual and directions (`details`), floor area, year built and floors (`details`), max stay, booking
    window, preparation time and advance notice (`stayRules`), pet fee and damage deposit (`policies`),
    last-minute and early-bird discounts (`pricing`), the check-in guide (`checkinGuide`), permit
    numbers (`permits`) and whether the listing's fees are copied to Booking.com
    (`policies.booking.copyFees`). A wrong value is refused with `422 invalid_params` naming the field,
    and nothing is written.

    **Multilingual:** send `locale` to say which language this copy is in (`it`, `pt-BR`, …). Canonical
    content is stored per locale, so each language keeps its own row instead of overwriting the English
    one. Omit it for English.

    **Local write only — NOT a channel publish.** This mutates Repull's own copy of the content. It does
    NOT push to Airbnb, Booking.com or Vrbo; it marks the channels dirty so a later publish knows what
    changed. Distribution stays a separate explicit step: `POST /v1/listings/{id}/publish/airbnb`,
    `/publish/booking` or `/publish/vrbo` (each creates the listing on the channel, or updates the one
    already there). To change one channel only, use its own endpoints
    (`/v1/channels/airbnb/listings/{id}/…`, `/v1/channels/vrbo/listings/{id}/…`).

    **Photos:** `photos` is a list of hosted image URLs (or structured refs) saved to the listing in
    order: a full replacement by default, or added after the existing ones with `photosMode:
    \"append\"`. A publish sends them to the channels. An array with no valid http(s) URL is reported in
    `deferred` and the existing photos are left alone. A photo ref can put the photo in one of the
    listing's rooms (`roomId`, a `rooms[].id`) and tag it (`tags`, channel-neutral: `exterior`,
    `bedroom`, `view`, …); a publish maps both to each channel — the Airbnb photo tour, Booking.com
    photo tags, Expedia property vs room type — and lists what a channel cannot take in its `warnings`.
    See https://repull.dev/docs/create-a-listing#photo-rooms-tags.

    Cross-tenant access (a listing that belongs to a different workspace) returns 404 — never 403. This
    endpoint is served even when the account is over the plan-listings cap, since editing content on a
    listing you already own never grows the portfolio.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Airbnb properties.** For a listing Airbnb has grouped into a property (`airbnbPropertyId`),
    `appliedTo.property` names the changed sections Airbnb holds at the property level (`address`,
    `checkInOut`, `policies`): on Airbnb they are the same for every room of the property. `property` is
    `[]` for any other listing.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        body (ListingContentUpdateRequest): Canonical PMS-owned listing content. Every field is
            optional — this is a partial update, only the fields you send are written; absent fields
            are left untouched. This is a LOCAL write only: it does NOT push to Airbnb/Booking.com.
            Distribution is a separate explicit publish step. `photos` are ingested by URL and
            attached to the listing in order (full-replace by default, or append via `photosMode`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListingContentUpdateResponse
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ListingContentUpdateRequest,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ListingContentUpdateResponse]:
    r""" Update canonical listing content

     Write your PMS's canonical listing content — title, description, amenities, address, occupancy, and
    policies — into a Repull listing, making it the source of truth. This is the flagship \"the PMS owns
    listing content, Repull distributes it\" enabler.

    **Listings managed in a connected PMS** (Guesty, Hostaway, …): the PMS owns their content, so title,
    descriptions, check-in/out times, capacity, amenities, house rules, address and added photos are
    written to the PMS first; Repull keeps only what it accepted (refused sections are in `deferred`,
    its per-section outcome in `pms`). A section that PMS cannot write returns `422
    pms_write_unsupported` naming it when nothing was applied (or is listed in `deferred` when other
    sections were); `GET /v1/listings/{id}` → `capabilities.pms.listings` says which sections it takes.
    A PMS whose connector writes no listing content at all (Mews, Cloudbeds, Lodgify, …) keeps today's
    behaviour: the content is written to Repull only. Send photos with `photosMode: \"append\"` —
    replacing a PMS listing's photo set needs the PMS's own photo ids. A revoked PMS connection is `403
    connection_reauth_required`.

    **Partial update:** every field is optional. Only the fields you send are written; absent fields are
    left untouched. `amenities` is a FULL replacement of the amenity set (omit to leave untouched, send
    `[]` to clear).

    **Everything a publish sends is settable here:** besides title, descriptions, amenities, address,
    occupancy, rooms, rates and policies, that includes the other description sections (`space`,
    `guestAccess`, `interactionWithGuests`, `neighborhoodOverview`, `transit`, `notes`), WiFi, house
    manual and directions (`details`), floor area, year built and floors (`details`), max stay, booking
    window, preparation time and advance notice (`stayRules`), pet fee and damage deposit (`policies`),
    last-minute and early-bird discounts (`pricing`), the check-in guide (`checkinGuide`), permit
    numbers (`permits`) and whether the listing's fees are copied to Booking.com
    (`policies.booking.copyFees`). A wrong value is refused with `422 invalid_params` naming the field,
    and nothing is written.

    **Multilingual:** send `locale` to say which language this copy is in (`it`, `pt-BR`, …). Canonical
    content is stored per locale, so each language keeps its own row instead of overwriting the English
    one. Omit it for English.

    **Local write only — NOT a channel publish.** This mutates Repull's own copy of the content. It does
    NOT push to Airbnb, Booking.com or Vrbo; it marks the channels dirty so a later publish knows what
    changed. Distribution stays a separate explicit step: `POST /v1/listings/{id}/publish/airbnb`,
    `/publish/booking` or `/publish/vrbo` (each creates the listing on the channel, or updates the one
    already there). To change one channel only, use its own endpoints
    (`/v1/channels/airbnb/listings/{id}/…`, `/v1/channels/vrbo/listings/{id}/…`).

    **Photos:** `photos` is a list of hosted image URLs (or structured refs) saved to the listing in
    order: a full replacement by default, or added after the existing ones with `photosMode:
    \"append\"`. A publish sends them to the channels. An array with no valid http(s) URL is reported in
    `deferred` and the existing photos are left alone. A photo ref can put the photo in one of the
    listing's rooms (`roomId`, a `rooms[].id`) and tag it (`tags`, channel-neutral: `exterior`,
    `bedroom`, `view`, …); a publish maps both to each channel — the Airbnb photo tour, Booking.com
    photo tags, Expedia property vs room type — and lists what a channel cannot take in its `warnings`.
    See https://repull.dev/docs/create-a-listing#photo-rooms-tags.

    Cross-tenant access (a listing that belongs to a different workspace) returns 404 — never 403. This
    endpoint is served even when the account is over the plan-listings cap, since editing content on a
    listing you already own never grows the portfolio.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Airbnb properties.** For a listing Airbnb has grouped into a property (`airbnbPropertyId`),
    `appliedTo.property` names the changed sections Airbnb holds at the property level (`address`,
    `checkInOut`, `policies`): on Airbnb they are the same for every room of the property. `property` is
    `[]` for any other listing.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        body (ListingContentUpdateRequest): Canonical PMS-owned listing content. Every field is
            optional — this is a partial update, only the fields you send are written; absent fields
            are left untouched. This is a LOCAL write only: it does NOT push to Airbnb/Booking.com.
            Distribution is a separate explicit publish step. `photos` are ingested by URL and
            attached to the listing in order (full-replace by default, or append via `photosMode`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListingContentUpdateResponse]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ListingContentUpdateRequest,
    idempotency_key: str | Unset = UNSET,

) -> Error | ListingContentUpdateResponse | None:
    r""" Update canonical listing content

     Write your PMS's canonical listing content — title, description, amenities, address, occupancy, and
    policies — into a Repull listing, making it the source of truth. This is the flagship \"the PMS owns
    listing content, Repull distributes it\" enabler.

    **Listings managed in a connected PMS** (Guesty, Hostaway, …): the PMS owns their content, so title,
    descriptions, check-in/out times, capacity, amenities, house rules, address and added photos are
    written to the PMS first; Repull keeps only what it accepted (refused sections are in `deferred`,
    its per-section outcome in `pms`). A section that PMS cannot write returns `422
    pms_write_unsupported` naming it when nothing was applied (or is listed in `deferred` when other
    sections were); `GET /v1/listings/{id}` → `capabilities.pms.listings` says which sections it takes.
    A PMS whose connector writes no listing content at all (Mews, Cloudbeds, Lodgify, …) keeps today's
    behaviour: the content is written to Repull only. Send photos with `photosMode: \"append\"` —
    replacing a PMS listing's photo set needs the PMS's own photo ids. A revoked PMS connection is `403
    connection_reauth_required`.

    **Partial update:** every field is optional. Only the fields you send are written; absent fields are
    left untouched. `amenities` is a FULL replacement of the amenity set (omit to leave untouched, send
    `[]` to clear).

    **Everything a publish sends is settable here:** besides title, descriptions, amenities, address,
    occupancy, rooms, rates and policies, that includes the other description sections (`space`,
    `guestAccess`, `interactionWithGuests`, `neighborhoodOverview`, `transit`, `notes`), WiFi, house
    manual and directions (`details`), floor area, year built and floors (`details`), max stay, booking
    window, preparation time and advance notice (`stayRules`), pet fee and damage deposit (`policies`),
    last-minute and early-bird discounts (`pricing`), the check-in guide (`checkinGuide`), permit
    numbers (`permits`) and whether the listing's fees are copied to Booking.com
    (`policies.booking.copyFees`). A wrong value is refused with `422 invalid_params` naming the field,
    and nothing is written.

    **Multilingual:** send `locale` to say which language this copy is in (`it`, `pt-BR`, …). Canonical
    content is stored per locale, so each language keeps its own row instead of overwriting the English
    one. Omit it for English.

    **Local write only — NOT a channel publish.** This mutates Repull's own copy of the content. It does
    NOT push to Airbnb, Booking.com or Vrbo; it marks the channels dirty so a later publish knows what
    changed. Distribution stays a separate explicit step: `POST /v1/listings/{id}/publish/airbnb`,
    `/publish/booking` or `/publish/vrbo` (each creates the listing on the channel, or updates the one
    already there). To change one channel only, use its own endpoints
    (`/v1/channels/airbnb/listings/{id}/…`, `/v1/channels/vrbo/listings/{id}/…`).

    **Photos:** `photos` is a list of hosted image URLs (or structured refs) saved to the listing in
    order: a full replacement by default, or added after the existing ones with `photosMode:
    \"append\"`. A publish sends them to the channels. An array with no valid http(s) URL is reported in
    `deferred` and the existing photos are left alone. A photo ref can put the photo in one of the
    listing's rooms (`roomId`, a `rooms[].id`) and tag it (`tags`, channel-neutral: `exterior`,
    `bedroom`, `view`, …); a publish maps both to each channel — the Airbnb photo tour, Booking.com
    photo tags, Expedia property vs room type — and lists what a channel cannot take in its `warnings`.
    See https://repull.dev/docs/create-a-listing#photo-rooms-tags.

    Cross-tenant access (a listing that belongs to a different workspace) returns 404 — never 403. This
    endpoint is served even when the account is over the plan-listings cap, since editing content on a
    listing you already own never grows the portfolio.

    Returns `403 listing_inactive` when the listing is inactive. An inactive listing's data is kept, but
    it cannot be read or changed through the API until it is activated. Activating it imports anything
    it is missing, including its calendar.

    **Airbnb properties.** For a listing Airbnb has grouped into a property (`airbnbPropertyId`),
    `appliedTo.property` names the changed sections Airbnb holds at the property level (`address`,
    `checkInOut`, `policies`): on Airbnb they are the same for every room of the property. `property` is
    `[]` for any other listing.

    Args:
        id (int):
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        body (ListingContentUpdateRequest): Canonical PMS-owned listing content. Every field is
            optional — this is a partial update, only the fields you send are written; absent fields
            are left untouched. This is a LOCAL write only: it does NOT push to Airbnb/Booking.com.
            Distribution is a separate explicit publish step. `photos` are ingested by URL and
            attached to the listing in order (full-replace by default, or append via `photosMode`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListingContentUpdateResponse
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
