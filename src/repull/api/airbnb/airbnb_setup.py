from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.airbnb_setup_body import AirbnbSetupBody
from ...models.airbnb_setup_response_200 import AirbnbSetupResponse200
from ...models.airbnb_setup_response_201 import AirbnbSetupResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: AirbnbSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/channels/airbnb/setup",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error | None:
    if response.status_code == 200:
        response_200 = AirbnbSetupResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = AirbnbSetupResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error]:
    """ Airbnb multi-unit property setup actions

     Build and manage an Airbnb **multi-unit property**: one building (a B&B, a serviced-apartment block)
    whose bookable rooms are listings. The property owns the settings every room shares — address,
    check-in/out, house rules (pets, events, commercial photography, lock-up), Instant Book, the
    cancellation policy, directions and the house manual — and its own photos and spaces. Each room
    keeps its name, texts, photos, amenities, price, calendar and units. A property is listed in `GET
    /v1/hotels` as `airbnb:<propertyId>`; `GET /v1/channels/airbnb/properties/{id}` shows it in full.

    Select the step with `action`. Every action needs a **Full access** Airbnb connection (`403
    forbidden` otherwise; nothing is changed).

    ## Building a property

    - `create-property` — create a property (`type`: `BNB` or `SERVICED_APARTMENT`; optional `name`).
    When the workspace has several Airbnb accounts, send `host_id`. Send `listing_id` to copy that
    Airbnb listing's address, check-in/out, pets/events rules and cancellation policy to the new
    property (`seeded` names what was copied). The property starts `in_progress`, not visible to guests.
    Send an `Idempotency-Key`: a retry with the same key returns the same property instead of creating a
    second one. Returns 201.
    - `add-room` — create a Repull listing on Airbnb as a NEW room inside the property (`property_id`,
    `listing_id`). The room takes the property's shared settings, so the listing needs no address of its
    own. Returns 201 with `pricingReadyAfter`: Airbnb can refuse prices for a new room for up to 24
    hours; prices it refused are sent again after that, automatically.
    - `link-listing` — move an EXISTING Airbnb listing into the property (`property_id`, `listing_id`).
    **Linking replaces the listing's shared settings with the property's**, and its name and summary
    become the room's; send `replace_settings: true` to accept that (`422 confirmation_required`
    otherwise). `replacedFromProperty` names what the property now sets. Repull pulls the room again;
    each change arrives as a `listing.updated` webhook.
    - `unlink-listing` — take a linked listing out of the property (`property_id`, `listing_id`). Airbnb
    restores only its title, not the settings linking replaced. A room created inside the property
    cannot be unlinked (`409 airbnb_room_cannot_unlink`).
    - `activate` — activate the property (`property_id`). **One-way.** The property turns `published` by
    itself once one of its rooms is published.
    - `delete-property` — delete the property AND every room in it (`property_id`, plus `confirm` equal
    to the property id). Refused with `409 property_has_upcoming_reservations` while any room has an
    upcoming stay. Cannot be undone.

    ## Limits

    A property holds at most **30 rooms**, or **5** for a B&B in France. `add-room` and `link-listing`
    check Airbnb's live count first and answer `409 airbnb_property_full`. Property ids are 19 digits:
    always send and store them as **strings**.

    ## Instant Book

    Instant Book is the property's setting. A property with rooms connected through an API can stay on
    Instant Book even when asked to turn it off, unless the connection is allowed Request to Book by
    Airbnb; Repull reads it back and says so in `warnings` (`instant_book_required_for_api_rooms`).

    Args:
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        body (AirbnbSetupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error | None:
    """ Airbnb multi-unit property setup actions

     Build and manage an Airbnb **multi-unit property**: one building (a B&B, a serviced-apartment block)
    whose bookable rooms are listings. The property owns the settings every room shares — address,
    check-in/out, house rules (pets, events, commercial photography, lock-up), Instant Book, the
    cancellation policy, directions and the house manual — and its own photos and spaces. Each room
    keeps its name, texts, photos, amenities, price, calendar and units. A property is listed in `GET
    /v1/hotels` as `airbnb:<propertyId>`; `GET /v1/channels/airbnb/properties/{id}` shows it in full.

    Select the step with `action`. Every action needs a **Full access** Airbnb connection (`403
    forbidden` otherwise; nothing is changed).

    ## Building a property

    - `create-property` — create a property (`type`: `BNB` or `SERVICED_APARTMENT`; optional `name`).
    When the workspace has several Airbnb accounts, send `host_id`. Send `listing_id` to copy that
    Airbnb listing's address, check-in/out, pets/events rules and cancellation policy to the new
    property (`seeded` names what was copied). The property starts `in_progress`, not visible to guests.
    Send an `Idempotency-Key`: a retry with the same key returns the same property instead of creating a
    second one. Returns 201.
    - `add-room` — create a Repull listing on Airbnb as a NEW room inside the property (`property_id`,
    `listing_id`). The room takes the property's shared settings, so the listing needs no address of its
    own. Returns 201 with `pricingReadyAfter`: Airbnb can refuse prices for a new room for up to 24
    hours; prices it refused are sent again after that, automatically.
    - `link-listing` — move an EXISTING Airbnb listing into the property (`property_id`, `listing_id`).
    **Linking replaces the listing's shared settings with the property's**, and its name and summary
    become the room's; send `replace_settings: true` to accept that (`422 confirmation_required`
    otherwise). `replacedFromProperty` names what the property now sets. Repull pulls the room again;
    each change arrives as a `listing.updated` webhook.
    - `unlink-listing` — take a linked listing out of the property (`property_id`, `listing_id`). Airbnb
    restores only its title, not the settings linking replaced. A room created inside the property
    cannot be unlinked (`409 airbnb_room_cannot_unlink`).
    - `activate` — activate the property (`property_id`). **One-way.** The property turns `published` by
    itself once one of its rooms is published.
    - `delete-property` — delete the property AND every room in it (`property_id`, plus `confirm` equal
    to the property id). Refused with `409 property_has_upcoming_reservations` while any room has an
    upcoming stay. Cannot be undone.

    ## Limits

    A property holds at most **30 rooms**, or **5** for a B&B in France. `add-room` and `link-listing`
    check Airbnb's live count first and answer `409 airbnb_property_full`. Property ids are 19 digits:
    always send and store them as **strings**.

    ## Instant Book

    Instant Book is the property's setting. A property with rooms connected through an API can stay on
    Instant Book even when asked to turn it off, unless the connection is allowed Request to Book by
    Airbnb; Repull reads it back and says so in `warnings` (`instant_book_required_for_api_rooms`).

    Args:
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        body (AirbnbSetupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error]:
    """ Airbnb multi-unit property setup actions

     Build and manage an Airbnb **multi-unit property**: one building (a B&B, a serviced-apartment block)
    whose bookable rooms are listings. The property owns the settings every room shares — address,
    check-in/out, house rules (pets, events, commercial photography, lock-up), Instant Book, the
    cancellation policy, directions and the house manual — and its own photos and spaces. Each room
    keeps its name, texts, photos, amenities, price, calendar and units. A property is listed in `GET
    /v1/hotels` as `airbnb:<propertyId>`; `GET /v1/channels/airbnb/properties/{id}` shows it in full.

    Select the step with `action`. Every action needs a **Full access** Airbnb connection (`403
    forbidden` otherwise; nothing is changed).

    ## Building a property

    - `create-property` — create a property (`type`: `BNB` or `SERVICED_APARTMENT`; optional `name`).
    When the workspace has several Airbnb accounts, send `host_id`. Send `listing_id` to copy that
    Airbnb listing's address, check-in/out, pets/events rules and cancellation policy to the new
    property (`seeded` names what was copied). The property starts `in_progress`, not visible to guests.
    Send an `Idempotency-Key`: a retry with the same key returns the same property instead of creating a
    second one. Returns 201.
    - `add-room` — create a Repull listing on Airbnb as a NEW room inside the property (`property_id`,
    `listing_id`). The room takes the property's shared settings, so the listing needs no address of its
    own. Returns 201 with `pricingReadyAfter`: Airbnb can refuse prices for a new room for up to 24
    hours; prices it refused are sent again after that, automatically.
    - `link-listing` — move an EXISTING Airbnb listing into the property (`property_id`, `listing_id`).
    **Linking replaces the listing's shared settings with the property's**, and its name and summary
    become the room's; send `replace_settings: true` to accept that (`422 confirmation_required`
    otherwise). `replacedFromProperty` names what the property now sets. Repull pulls the room again;
    each change arrives as a `listing.updated` webhook.
    - `unlink-listing` — take a linked listing out of the property (`property_id`, `listing_id`). Airbnb
    restores only its title, not the settings linking replaced. A room created inside the property
    cannot be unlinked (`409 airbnb_room_cannot_unlink`).
    - `activate` — activate the property (`property_id`). **One-way.** The property turns `published` by
    itself once one of its rooms is published.
    - `delete-property` — delete the property AND every room in it (`property_id`, plus `confirm` equal
    to the property id). Refused with `409 property_has_upcoming_reservations` while any room has an
    upcoming stay. Cannot be undone.

    ## Limits

    A property holds at most **30 rooms**, or **5** for a B&B in France. `add-room` and `link-listing`
    check Airbnb's live count first and answer `409 airbnb_property_full`. Property ids are 19 digits:
    always send and store them as **strings**.

    ## Instant Book

    Instant Book is the property's setting. A property with rooms connected through an API can stay on
    Instant Book even when asked to turn it off, unless the connection is allowed Request to Book by
    Airbnb; Repull reads it back and says so in `warnings` (`instant_book_required_for_api_rooms`).

    Args:
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        body (AirbnbSetupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AirbnbSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error | None:
    """ Airbnb multi-unit property setup actions

     Build and manage an Airbnb **multi-unit property**: one building (a B&B, a serviced-apartment block)
    whose bookable rooms are listings. The property owns the settings every room shares — address,
    check-in/out, house rules (pets, events, commercial photography, lock-up), Instant Book, the
    cancellation policy, directions and the house manual — and its own photos and spaces. Each room
    keeps its name, texts, photos, amenities, price, calendar and units. A property is listed in `GET
    /v1/hotels` as `airbnb:<propertyId>`; `GET /v1/channels/airbnb/properties/{id}` shows it in full.

    Select the step with `action`. Every action needs a **Full access** Airbnb connection (`403
    forbidden` otherwise; nothing is changed).

    ## Building a property

    - `create-property` — create a property (`type`: `BNB` or `SERVICED_APARTMENT`; optional `name`).
    When the workspace has several Airbnb accounts, send `host_id`. Send `listing_id` to copy that
    Airbnb listing's address, check-in/out, pets/events rules and cancellation policy to the new
    property (`seeded` names what was copied). The property starts `in_progress`, not visible to guests.
    Send an `Idempotency-Key`: a retry with the same key returns the same property instead of creating a
    second one. Returns 201.
    - `add-room` — create a Repull listing on Airbnb as a NEW room inside the property (`property_id`,
    `listing_id`). The room takes the property's shared settings, so the listing needs no address of its
    own. Returns 201 with `pricingReadyAfter`: Airbnb can refuse prices for a new room for up to 24
    hours; prices it refused are sent again after that, automatically.
    - `link-listing` — move an EXISTING Airbnb listing into the property (`property_id`, `listing_id`).
    **Linking replaces the listing's shared settings with the property's**, and its name and summary
    become the room's; send `replace_settings: true` to accept that (`422 confirmation_required`
    otherwise). `replacedFromProperty` names what the property now sets. Repull pulls the room again;
    each change arrives as a `listing.updated` webhook.
    - `unlink-listing` — take a linked listing out of the property (`property_id`, `listing_id`). Airbnb
    restores only its title, not the settings linking replaced. A room created inside the property
    cannot be unlinked (`409 airbnb_room_cannot_unlink`).
    - `activate` — activate the property (`property_id`). **One-way.** The property turns `published` by
    itself once one of its rooms is published.
    - `delete-property` — delete the property AND every room in it (`property_id`, plus `confirm` equal
    to the property id). Refused with `409 property_has_upcoming_reservations` while any room has an
    upcoming stay. Cannot be undone.

    ## Limits

    A property holds at most **30 rooms**, or **5** for a B&B in France. `add-room` and `link-listing`
    check Airbnb's live count first and answer `409 airbnb_property_full`. Property ids are 19 digits:
    always send and store them as **strings**.

    ## Instant Book

    Instant Book is the property's setting. A property with rooms connected through an API can stay on
    Instant Book even when asked to turn it off, unless the connection is allowed Request to Book by
    Airbnb; Repull reads it back and says so in `warnings` (`instant_book_required_for_api_rooms`).

    Args:
        idempotency_key (str | Unset):  Example: 9f1c2f7e-4a3b-4f2e-9c8d-1b6a0e5d7c31.
        body (AirbnbSetupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AirbnbSetupResponse200 | AirbnbSetupResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
