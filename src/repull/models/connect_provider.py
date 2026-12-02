from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.connect_provider_category import ConnectProviderCategory
from ..models.connect_provider_connect_pattern import ConnectProviderConnectPattern
from ..models.connect_provider_status import ConnectProviderStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.connect_provider_migration_capabilities_type_0 import ConnectProviderMigrationCapabilitiesType0





T = TypeVar("T", bound="ConnectProvider")



@_attrs_define
class ConnectProvider:
    """ A channel the multi-channel Connect picker can show. Returned by `GET /v1/connect/providers` and consumed by SDKs
    that render their own picker UI.

        Attributes:
            id (str): Stable identifier passed back to /select-provider and used in /v1/connect/{provider} routes. Example:
                airbnb.
            display_name (str):  Example: Airbnb.
            category (ConnectProviderCategory): Category — OTAs are listing marketplaces; PMSes are property management
                systems; apps are tools that work on the workspace's data (PriceLabs).
            connect_pattern (ConnectProviderConnectPattern): How the host is connected. `oauth`: provider-side consent
                screen. `credentials`: hosted form collects API keys. `activation`: push-only handshake. `claim`: connectivity-
                provider designation in the channel's Extranet (Booking.com). `extranet`: the host signs in with their
                Booking.com Extranet user. `key`: an app — the hosted page shows a key the host pastes into the app, and the
                session completes on the app's first call.
            status (ConnectProviderStatus): Pickers should hide / disable `coming-soon` cards. `beta` cards are clickable
                but show a Beta pill. `request-only` is a PMS Repull doesn't connect yet, listed only with `includeRequestOnly`:
                picking it collects the host's access details for the Repull team, and the session ends as `requested` instead
                of connecting.
            logo_url (str): Logo URL — Clearbit stand-in until self-hosted SVGs land.
            description (str):  Example: OAuth consent — host approves access in one click..
            docs_url (str):  Example: https://repull.dev/docs/channels/airbnb.
            aliases (list[str] | None | Unset): Optional friendly aliases the picker's search box can match. Example:
                ['airbnb', 'abnb'].
            requires_partner_app (bool | Unset): PMS providers Repull has no app of its own for (Tokeet): hosts connect only
                through your own partner app on that PMS, added under Partner apps on your repull.dev Connect page
                (https://repull.dev/dashboard/connect#partner-apps). Without one, the hosted picker shows the card as "Partner
                app needed" and `select-provider` refuses it. Omitted when false. See https://repull.dev/docs/connect/partner-
                apps. Example: True.
            migration_capabilities (ConnectProviderMigrationCapabilitiesType0 | None | Unset): PMS providers: what Repull
                Migrate can carry across, per entity — `{ read: { listings: { level, notes }, … }, write: { … } }` with `level`
                `full` | `partial` | `none`. `null` for channels (OTAs).
     """

    id: str
    display_name: str
    category: ConnectProviderCategory
    connect_pattern: ConnectProviderConnectPattern
    status: ConnectProviderStatus
    logo_url: str
    description: str
    docs_url: str
    aliases: list[str] | None | Unset = UNSET
    requires_partner_app: bool | Unset = UNSET
    migration_capabilities: ConnectProviderMigrationCapabilitiesType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.connect_provider_migration_capabilities_type_0 import ConnectProviderMigrationCapabilitiesType0
        id = self.id

        display_name = self.display_name

        category = self.category.value

        connect_pattern = self.connect_pattern.value

        status = self.status.value

        logo_url = self.logo_url

        description = self.description

        docs_url = self.docs_url

        aliases: list[str] | None | Unset
        if isinstance(self.aliases, Unset):
            aliases = UNSET
        elif isinstance(self.aliases, list):
            aliases = self.aliases


        else:
            aliases = self.aliases

        requires_partner_app = self.requires_partner_app

        migration_capabilities: dict[str, Any] | None | Unset
        if isinstance(self.migration_capabilities, Unset):
            migration_capabilities = UNSET
        elif isinstance(self.migration_capabilities, ConnectProviderMigrationCapabilitiesType0):
            migration_capabilities = self.migration_capabilities.to_dict()
        else:
            migration_capabilities = self.migration_capabilities


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "displayName": display_name,
            "category": category,
            "connectPattern": connect_pattern,
            "status": status,
            "logoUrl": logo_url,
            "description": description,
            "docsUrl": docs_url,
        })
        if aliases is not UNSET:
            field_dict["aliases"] = aliases
        if requires_partner_app is not UNSET:
            field_dict["requiresPartnerApp"] = requires_partner_app
        if migration_capabilities is not UNSET:
            field_dict["migrationCapabilities"] = migration_capabilities

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connect_provider_migration_capabilities_type_0 import ConnectProviderMigrationCapabilitiesType0
        d = dict(src_dict)
        id = d.pop("id")

        display_name = d.pop("displayName")

        category = ConnectProviderCategory(d.pop("category"))




        connect_pattern = ConnectProviderConnectPattern(d.pop("connectPattern"))




        status = ConnectProviderStatus(d.pop("status"))




        logo_url = d.pop("logoUrl")

        description = d.pop("description")

        docs_url = d.pop("docsUrl")

        def _parse_aliases(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                aliases_type_0 = cast(list[str], data)

                return aliases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        aliases = _parse_aliases(d.pop("aliases", UNSET))


        requires_partner_app = d.pop("requiresPartnerApp", UNSET)

        def _parse_migration_capabilities(data: object) -> ConnectProviderMigrationCapabilitiesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                migration_capabilities_type_0 = ConnectProviderMigrationCapabilitiesType0.from_dict(data)



                return migration_capabilities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectProviderMigrationCapabilitiesType0 | None | Unset, data)

        migration_capabilities = _parse_migration_capabilities(d.pop("migrationCapabilities", UNSET))


        connect_provider = cls(
            id=id,
            display_name=display_name,
            category=category,
            connect_pattern=connect_pattern,
            status=status,
            logo_url=logo_url,
            description=description,
            docs_url=docs_url,
            aliases=aliases,
            requires_partner_app=requires_partner_app,
            migration_capabilities=migration_capabilities,
        )


        connect_provider.additional_properties = d
        return connect_provider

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
