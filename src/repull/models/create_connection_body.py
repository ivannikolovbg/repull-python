from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_connection_body_access_type import CreateConnectionBodyAccessType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_connection_body_workspace import CreateConnectionBodyWorkspace





T = TypeVar("T", bound="CreateConnectionBody")



@_attrs_define
class CreateConnectionBody:
    """ Provider-specific credentials (apiKey, clientId/clientSecret, etc.) or OAuth init params for Airbnb.

        Attributes:
            redirect_url (str | Unset): Airbnb, Booking.com and PriceLabs — where to send the user after they finish (or
                cancel) the hosted connect flow. Every return to it carries `status` (`connected`, `cancelled`, `error` with a
                `code`, `expired`, `pending` when the host chose to finish later, or `requested` for a request-only PMS),
                `sessionId` (the id this call returns) and `state` when you sent one; a connected return adds `connectionId` and
                `externalAccountId` (and `hostId` for Airbnb). Your existing query string is kept.
            access_type (CreateConnectionBodyAccessType | Unset): Airbnb only — selects the OAuth scope set. 'read_only'
                grants read-only scopes; 'messaging' (shown to hosts as "Messaging & reviews") grants read scopes plus message
                read/send and review writes (reply to guest reviews, submit host reviews — Airbnb's reviews_write) but NOT
                property management, so it can coexist with another app (e.g. an existing PMS) that already holds property
                management on the same Airbnb account; 'full_access' (default) grants full host scopes including the exclusive
                property management (only one app per Airbnb account can hold it). The hosted consent screen normally lets the
                host pick a tier; passing `accessType` explicitly fixes the tier and hides that choice, so the host can only
                continue with the tier you requested. Omit it to let the host choose. Default:
                CreateConnectionBodyAccessType.FULL_ACCESS.
            reservation_history_months (int | Unset): Airbnb — how many months of past reservations the first import pulls
                (1–60). Omit it for the default window. Upcoming stays are always imported. A wider window takes longer to
                import, because every extra month is more stays to fetch. Example: 24.
            state (None | str | Unset): Your own correlation token, e.g. your user id (at most 500 characters), for every
                hosted flow (Airbnb, Booking.com, PriceLabs). Echoed in this response, on every redirect back (`&state=`,
                whatever the outcome), in the popup message, and in the `connect.session.completed` webhook. Without it, match
                the return by `sessionId`.
            workspace (CreateConnectionBodyWorkspace | Unset): PriceLabs only: open a new sub-workspace for this host and
                connect PriceLabs there (its id is returned as `workspaceId`). Don't send it together with `X-Workspace-Id`.
            locale (None | str | Unset): Airbnb and Booking.com — optional UI language for the hosted Connect pages. Accepts
                any supported locale code (currently `en`, `fr`, `de`, `es`, `it`, `nl`, `pt`, `pl`, `vi`, `id`, `th`, `zh`,
                `ja`, `he`; `he` renders right to left); unknown codes are ignored and resolution falls back to the workspace
                `default_language`, then `Accept-Language`, then `en`. Example: fr.
     """

    redirect_url: str | Unset = UNSET
    access_type: CreateConnectionBodyAccessType | Unset = CreateConnectionBodyAccessType.FULL_ACCESS
    reservation_history_months: int | Unset = UNSET
    state: None | str | Unset = UNSET
    workspace: CreateConnectionBodyWorkspace | Unset = UNSET
    locale: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_connection_body_workspace import CreateConnectionBodyWorkspace
        redirect_url = self.redirect_url

        access_type: str | Unset = UNSET
        if not isinstance(self.access_type, Unset):
            access_type = self.access_type.value


        reservation_history_months = self.reservation_history_months

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        workspace: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workspace, Unset):
            workspace = self.workspace.to_dict()

        locale: None | str | Unset
        if isinstance(self.locale, Unset):
            locale = UNSET
        else:
            locale = self.locale


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if redirect_url is not UNSET:
            field_dict["redirectUrl"] = redirect_url
        if access_type is not UNSET:
            field_dict["accessType"] = access_type
        if reservation_history_months is not UNSET:
            field_dict["reservationHistoryMonths"] = reservation_history_months
        if state is not UNSET:
            field_dict["state"] = state
        if workspace is not UNSET:
            field_dict["workspace"] = workspace
        if locale is not UNSET:
            field_dict["locale"] = locale

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_connection_body_workspace import CreateConnectionBodyWorkspace
        d = dict(src_dict)
        redirect_url = d.pop("redirectUrl", UNSET)

        _access_type = d.pop("accessType", UNSET)
        access_type: CreateConnectionBodyAccessType | Unset
        if isinstance(_access_type,  Unset):
            access_type = UNSET
        else:
            access_type = CreateConnectionBodyAccessType(_access_type)




        reservation_history_months = d.pop("reservationHistoryMonths", UNSET)

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))


        _workspace = d.pop("workspace", UNSET)
        workspace: CreateConnectionBodyWorkspace | Unset
        if isinstance(_workspace,  Unset):
            workspace = UNSET
        else:
            workspace = CreateConnectionBodyWorkspace.from_dict(_workspace)




        def _parse_locale(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locale = _parse_locale(d.pop("locale", UNSET))


        create_connection_body = cls(
            redirect_url=redirect_url,
            access_type=access_type,
            reservation_history_months=reservation_history_months,
            state=state,
            workspace=workspace,
            locale=locale,
        )


        create_connection_body.additional_properties = d
        return create_connection_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
