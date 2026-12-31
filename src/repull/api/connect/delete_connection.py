from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_connection_response_200 import DeleteConnectionResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    provider: str,
    *,
    account_id: str | Unset = UNSET,
    id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["accountId"] = account_id

    params["id"] = id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/connect/{provider}".format(provider=quote(str(provider), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DeleteConnectionResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteConnectionResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DeleteConnectionResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    account_id: str | Unset = UNSET,
    id: str | Unset = UNSET,

) -> Response[DeleteConnectionResponse200 | Error]:
    """ Disconnect provider

     Disconnect ONE connected account of a provider from this workspace. Supported for `airbnb`,
    `booking`, `booking-extranet-login`, `vrbo-login` and every PMS (`guesty`, `hostaway`, `hospitable`,
    …). `vrbo` works the same as `vrbo-login` when the workspace's Vrbo connection is a Vrbo login
    (sign-in); the official Vrbo connection answers `501`.

    **Which account.** Pass `accountId` — for Airbnb the host id (`accounts[].externalAccountId` from
    `GET /v1/connect/airbnb`), for Booking.com the hotel id, for `booking-extranet-login` the login's
    Booking.com account id (`accounts[].externalAccountId` from `GET /v1/connect/booking-extranet-
    login`), for `vrbo-login` the sign-in's Vrbo account id (`accounts[].externalAccountId` from `GET
    /v1/connect/vrbo-login`; the old sign-in id still works until 2027-02-12). It is optional only when
    the workspace has exactly one account for the provider. With several and no `accountId`, the call
    returns `422` with the account ids in `valid_values` instead of guessing. An `accountId` that is not
    connected to this workspace returns `404`. Disconnecting one account leaves the others connected.

    **What happens.** The account's stored authorization is removed and it stops syncing. Its listings
    are **deactivated**, not deleted: they stop counting toward your plan's listing limit, their data is
    kept, and they are returned in `listingsDeactivated`. A listing that is still connected through
    another account or channel stays active.

    **Reconnecting.** Reconnect the same account through Connect — the same Airbnb host, Booking.com
    property or PMS account, in the same workspace — and the listings this disconnect deactivated are
    switched back on automatically. Only those: a listing that was already inactive before the
    disconnect (held back by your plan, unlisted on Airbnb, or switched off by you) stays inactive, and
    so does one you activated and deactivated again in between. Your plan's listing limit still applies:
    listings past it stay inactive with `inactiveReason: plan_limit`. Connecting a different account
    restores nothing. For a Vrbo login or a Booking.com Extranet login, activate the listings after
    reconnecting with `POST /v1/listings/status`.

    The change is all or nothing. For Airbnb, the host can also revoke access on Airbnb's side (Account
    → Privacy & sharing → Connected apps); that alone does not update this workspace, so call this
    endpoint as well.

    **Airbnb listings are released on Airbnb.** Disconnecting an Airbnb account also tells Airbnb to
    stop syncing each of its listings with Repull (the listing's sync setting on Airbnb goes back to
    unconnected), so Airbnb no longer lists Repull as the software managing them; the listings stay live
    on Airbnb and the host manages them there. A listing that another of your workspaces still uses
    through the same connected Airbnb account is left connected. Reconnecting the account connects the
    listings again.

    **Booking.com Extranet login.** The login stops syncing, its hotels are kept but made inactive, and
    its listings are deactivated as above. Its connection record stays, with status `disconnected`; the
    response carries its `connectionId`. Sends `account.disconnected` with reason `manual_disconnect`.
    Nothing changes on Booking.com: the user the host invited stays in their Extranet until the host
    removes it there (Account → Users). To connect again, start a new Connect session.

    **PMS.** A workspace has one connection per PMS, so no `accountId` is needed. Disconnecting stops
    syncing, clears the stored credentials and deactivates the connection's listings; nothing is
    deleted, and reservations and messages stay. The response also carries `connectionId`. The PMS's own
    webhook subscription is left in place, because the same PMS account can be connected to another
    workspace (such as a Repull Migrate workspace). Reconnect with a new Connect session.

    Other providers return `501 not_implemented` with instructions for disconnecting on the provider's
    side. That answer depends only on the provider, not on your workspace: an unsupported provider
    returns `501` whether or not you have a connection to it. `404 not_found` on a supported provider
    means this workspace has no connection to it (or, with `accountId`, that the account is not
    connected here).

    **PriceLabs (an app).** Revokes one PriceLabs connection (its key): PriceLabs loses access at once;
    nothing it already pushed changes and no listing is deactivated. Pass `id` (an `accounts[].id` from
    `GET /v1/connect/pricelabs`); it is optional only when the workspace has one connected. Sends
    `account.disconnected` with reason `manual_disconnect`.

    Args:
        provider (str):
        account_id (str | Unset):  Example: 143778955.
        id (str | Unset):  Example: 812.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteConnectionResponse200 | Error]
     """


    kwargs = _get_kwargs(
        provider=provider,
account_id=account_id,
id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    account_id: str | Unset = UNSET,
    id: str | Unset = UNSET,

) -> DeleteConnectionResponse200 | Error | None:
    """ Disconnect provider

     Disconnect ONE connected account of a provider from this workspace. Supported for `airbnb`,
    `booking`, `booking-extranet-login`, `vrbo-login` and every PMS (`guesty`, `hostaway`, `hospitable`,
    …). `vrbo` works the same as `vrbo-login` when the workspace's Vrbo connection is a Vrbo login
    (sign-in); the official Vrbo connection answers `501`.

    **Which account.** Pass `accountId` — for Airbnb the host id (`accounts[].externalAccountId` from
    `GET /v1/connect/airbnb`), for Booking.com the hotel id, for `booking-extranet-login` the login's
    Booking.com account id (`accounts[].externalAccountId` from `GET /v1/connect/booking-extranet-
    login`), for `vrbo-login` the sign-in's Vrbo account id (`accounts[].externalAccountId` from `GET
    /v1/connect/vrbo-login`; the old sign-in id still works until 2027-02-12). It is optional only when
    the workspace has exactly one account for the provider. With several and no `accountId`, the call
    returns `422` with the account ids in `valid_values` instead of guessing. An `accountId` that is not
    connected to this workspace returns `404`. Disconnecting one account leaves the others connected.

    **What happens.** The account's stored authorization is removed and it stops syncing. Its listings
    are **deactivated**, not deleted: they stop counting toward your plan's listing limit, their data is
    kept, and they are returned in `listingsDeactivated`. A listing that is still connected through
    another account or channel stays active.

    **Reconnecting.** Reconnect the same account through Connect — the same Airbnb host, Booking.com
    property or PMS account, in the same workspace — and the listings this disconnect deactivated are
    switched back on automatically. Only those: a listing that was already inactive before the
    disconnect (held back by your plan, unlisted on Airbnb, or switched off by you) stays inactive, and
    so does one you activated and deactivated again in between. Your plan's listing limit still applies:
    listings past it stay inactive with `inactiveReason: plan_limit`. Connecting a different account
    restores nothing. For a Vrbo login or a Booking.com Extranet login, activate the listings after
    reconnecting with `POST /v1/listings/status`.

    The change is all or nothing. For Airbnb, the host can also revoke access on Airbnb's side (Account
    → Privacy & sharing → Connected apps); that alone does not update this workspace, so call this
    endpoint as well.

    **Airbnb listings are released on Airbnb.** Disconnecting an Airbnb account also tells Airbnb to
    stop syncing each of its listings with Repull (the listing's sync setting on Airbnb goes back to
    unconnected), so Airbnb no longer lists Repull as the software managing them; the listings stay live
    on Airbnb and the host manages them there. A listing that another of your workspaces still uses
    through the same connected Airbnb account is left connected. Reconnecting the account connects the
    listings again.

    **Booking.com Extranet login.** The login stops syncing, its hotels are kept but made inactive, and
    its listings are deactivated as above. Its connection record stays, with status `disconnected`; the
    response carries its `connectionId`. Sends `account.disconnected` with reason `manual_disconnect`.
    Nothing changes on Booking.com: the user the host invited stays in their Extranet until the host
    removes it there (Account → Users). To connect again, start a new Connect session.

    **PMS.** A workspace has one connection per PMS, so no `accountId` is needed. Disconnecting stops
    syncing, clears the stored credentials and deactivates the connection's listings; nothing is
    deleted, and reservations and messages stay. The response also carries `connectionId`. The PMS's own
    webhook subscription is left in place, because the same PMS account can be connected to another
    workspace (such as a Repull Migrate workspace). Reconnect with a new Connect session.

    Other providers return `501 not_implemented` with instructions for disconnecting on the provider's
    side. That answer depends only on the provider, not on your workspace: an unsupported provider
    returns `501` whether or not you have a connection to it. `404 not_found` on a supported provider
    means this workspace has no connection to it (or, with `accountId`, that the account is not
    connected here).

    **PriceLabs (an app).** Revokes one PriceLabs connection (its key): PriceLabs loses access at once;
    nothing it already pushed changes and no listing is deactivated. Pass `id` (an `accounts[].id` from
    `GET /v1/connect/pricelabs`); it is optional only when the workspace has one connected. Sends
    `account.disconnected` with reason `manual_disconnect`.

    Args:
        provider (str):
        account_id (str | Unset):  Example: 143778955.
        id (str | Unset):  Example: 812.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteConnectionResponse200 | Error
     """


    return sync_detailed(
        provider=provider,
client=client,
account_id=account_id,
id=id,

    ).parsed

async def asyncio_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    account_id: str | Unset = UNSET,
    id: str | Unset = UNSET,

) -> Response[DeleteConnectionResponse200 | Error]:
    """ Disconnect provider

     Disconnect ONE connected account of a provider from this workspace. Supported for `airbnb`,
    `booking`, `booking-extranet-login`, `vrbo-login` and every PMS (`guesty`, `hostaway`, `hospitable`,
    …). `vrbo` works the same as `vrbo-login` when the workspace's Vrbo connection is a Vrbo login
    (sign-in); the official Vrbo connection answers `501`.

    **Which account.** Pass `accountId` — for Airbnb the host id (`accounts[].externalAccountId` from
    `GET /v1/connect/airbnb`), for Booking.com the hotel id, for `booking-extranet-login` the login's
    Booking.com account id (`accounts[].externalAccountId` from `GET /v1/connect/booking-extranet-
    login`), for `vrbo-login` the sign-in's Vrbo account id (`accounts[].externalAccountId` from `GET
    /v1/connect/vrbo-login`; the old sign-in id still works until 2027-02-12). It is optional only when
    the workspace has exactly one account for the provider. With several and no `accountId`, the call
    returns `422` with the account ids in `valid_values` instead of guessing. An `accountId` that is not
    connected to this workspace returns `404`. Disconnecting one account leaves the others connected.

    **What happens.** The account's stored authorization is removed and it stops syncing. Its listings
    are **deactivated**, not deleted: they stop counting toward your plan's listing limit, their data is
    kept, and they are returned in `listingsDeactivated`. A listing that is still connected through
    another account or channel stays active.

    **Reconnecting.** Reconnect the same account through Connect — the same Airbnb host, Booking.com
    property or PMS account, in the same workspace — and the listings this disconnect deactivated are
    switched back on automatically. Only those: a listing that was already inactive before the
    disconnect (held back by your plan, unlisted on Airbnb, or switched off by you) stays inactive, and
    so does one you activated and deactivated again in between. Your plan's listing limit still applies:
    listings past it stay inactive with `inactiveReason: plan_limit`. Connecting a different account
    restores nothing. For a Vrbo login or a Booking.com Extranet login, activate the listings after
    reconnecting with `POST /v1/listings/status`.

    The change is all or nothing. For Airbnb, the host can also revoke access on Airbnb's side (Account
    → Privacy & sharing → Connected apps); that alone does not update this workspace, so call this
    endpoint as well.

    **Airbnb listings are released on Airbnb.** Disconnecting an Airbnb account also tells Airbnb to
    stop syncing each of its listings with Repull (the listing's sync setting on Airbnb goes back to
    unconnected), so Airbnb no longer lists Repull as the software managing them; the listings stay live
    on Airbnb and the host manages them there. A listing that another of your workspaces still uses
    through the same connected Airbnb account is left connected. Reconnecting the account connects the
    listings again.

    **Booking.com Extranet login.** The login stops syncing, its hotels are kept but made inactive, and
    its listings are deactivated as above. Its connection record stays, with status `disconnected`; the
    response carries its `connectionId`. Sends `account.disconnected` with reason `manual_disconnect`.
    Nothing changes on Booking.com: the user the host invited stays in their Extranet until the host
    removes it there (Account → Users). To connect again, start a new Connect session.

    **PMS.** A workspace has one connection per PMS, so no `accountId` is needed. Disconnecting stops
    syncing, clears the stored credentials and deactivates the connection's listings; nothing is
    deleted, and reservations and messages stay. The response also carries `connectionId`. The PMS's own
    webhook subscription is left in place, because the same PMS account can be connected to another
    workspace (such as a Repull Migrate workspace). Reconnect with a new Connect session.

    Other providers return `501 not_implemented` with instructions for disconnecting on the provider's
    side. That answer depends only on the provider, not on your workspace: an unsupported provider
    returns `501` whether or not you have a connection to it. `404 not_found` on a supported provider
    means this workspace has no connection to it (or, with `accountId`, that the account is not
    connected here).

    **PriceLabs (an app).** Revokes one PriceLabs connection (its key): PriceLabs loses access at once;
    nothing it already pushed changes and no listing is deactivated. Pass `id` (an `accounts[].id` from
    `GET /v1/connect/pricelabs`); it is optional only when the workspace has one connected. Sends
    `account.disconnected` with reason `manual_disconnect`.

    Args:
        provider (str):
        account_id (str | Unset):  Example: 143778955.
        id (str | Unset):  Example: 812.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteConnectionResponse200 | Error]
     """


    kwargs = _get_kwargs(
        provider=provider,
account_id=account_id,
id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    account_id: str | Unset = UNSET,
    id: str | Unset = UNSET,

) -> DeleteConnectionResponse200 | Error | None:
    """ Disconnect provider

     Disconnect ONE connected account of a provider from this workspace. Supported for `airbnb`,
    `booking`, `booking-extranet-login`, `vrbo-login` and every PMS (`guesty`, `hostaway`, `hospitable`,
    …). `vrbo` works the same as `vrbo-login` when the workspace's Vrbo connection is a Vrbo login
    (sign-in); the official Vrbo connection answers `501`.

    **Which account.** Pass `accountId` — for Airbnb the host id (`accounts[].externalAccountId` from
    `GET /v1/connect/airbnb`), for Booking.com the hotel id, for `booking-extranet-login` the login's
    Booking.com account id (`accounts[].externalAccountId` from `GET /v1/connect/booking-extranet-
    login`), for `vrbo-login` the sign-in's Vrbo account id (`accounts[].externalAccountId` from `GET
    /v1/connect/vrbo-login`; the old sign-in id still works until 2027-02-12). It is optional only when
    the workspace has exactly one account for the provider. With several and no `accountId`, the call
    returns `422` with the account ids in `valid_values` instead of guessing. An `accountId` that is not
    connected to this workspace returns `404`. Disconnecting one account leaves the others connected.

    **What happens.** The account's stored authorization is removed and it stops syncing. Its listings
    are **deactivated**, not deleted: they stop counting toward your plan's listing limit, their data is
    kept, and they are returned in `listingsDeactivated`. A listing that is still connected through
    another account or channel stays active.

    **Reconnecting.** Reconnect the same account through Connect — the same Airbnb host, Booking.com
    property or PMS account, in the same workspace — and the listings this disconnect deactivated are
    switched back on automatically. Only those: a listing that was already inactive before the
    disconnect (held back by your plan, unlisted on Airbnb, or switched off by you) stays inactive, and
    so does one you activated and deactivated again in between. Your plan's listing limit still applies:
    listings past it stay inactive with `inactiveReason: plan_limit`. Connecting a different account
    restores nothing. For a Vrbo login or a Booking.com Extranet login, activate the listings after
    reconnecting with `POST /v1/listings/status`.

    The change is all or nothing. For Airbnb, the host can also revoke access on Airbnb's side (Account
    → Privacy & sharing → Connected apps); that alone does not update this workspace, so call this
    endpoint as well.

    **Airbnb listings are released on Airbnb.** Disconnecting an Airbnb account also tells Airbnb to
    stop syncing each of its listings with Repull (the listing's sync setting on Airbnb goes back to
    unconnected), so Airbnb no longer lists Repull as the software managing them; the listings stay live
    on Airbnb and the host manages them there. A listing that another of your workspaces still uses
    through the same connected Airbnb account is left connected. Reconnecting the account connects the
    listings again.

    **Booking.com Extranet login.** The login stops syncing, its hotels are kept but made inactive, and
    its listings are deactivated as above. Its connection record stays, with status `disconnected`; the
    response carries its `connectionId`. Sends `account.disconnected` with reason `manual_disconnect`.
    Nothing changes on Booking.com: the user the host invited stays in their Extranet until the host
    removes it there (Account → Users). To connect again, start a new Connect session.

    **PMS.** A workspace has one connection per PMS, so no `accountId` is needed. Disconnecting stops
    syncing, clears the stored credentials and deactivates the connection's listings; nothing is
    deleted, and reservations and messages stay. The response also carries `connectionId`. The PMS's own
    webhook subscription is left in place, because the same PMS account can be connected to another
    workspace (such as a Repull Migrate workspace). Reconnect with a new Connect session.

    Other providers return `501 not_implemented` with instructions for disconnecting on the provider's
    side. That answer depends only on the provider, not on your workspace: an unsupported provider
    returns `501` whether or not you have a connection to it. `404 not_found` on a supported provider
    means this workspace has no connection to it (or, with `accountId`, that the account is not
    connected here).

    **PriceLabs (an app).** Revokes one PriceLabs connection (its key): PriceLabs loses access at once;
    nothing it already pushed changes and no listing is deactivated. Pass `id` (an `accounts[].id` from
    `GET /v1/connect/pricelabs`); it is optional only when the workspace has one connected. Sends
    `account.disconnected` with reason `manual_disconnect`.

    Args:
        provider (str):
        account_id (str | Unset):  Example: 143778955.
        id (str | Unset):  Example: 812.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteConnectionResponse200 | Error
     """


    return (await asyncio_detailed(
        provider=provider,
client=client,
account_id=account_id,
id=id,

    )).parsed
