from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="InventoryCapabilities")



@_attrs_define
class InventoryCapabilities:
    """ Unit blocks and group holds for this listing (or any listing of a connection): the connector, the connection and its
    write policy (`reservations.api`) must all allow it. A `false` flag answers `422 pms_write_unsupported` (or `409
    pms_writes_off` / `no_connection`, as `notes` says).

        Attributes:
            provider (None | str | Unset):  Example: cloudbeds.
            unit_blocks (bool | Unset): `POST /v1/unit-blocks` with `type` `blocked` or `out_of_service`, and `DELETE
                /v1/unit-blocks/{id}`.
            unit_block_holds (bool | Unset): `type: "hold"` — units kept for a named guest for `holdHours`.
            group_holds (bool | Unset): `POST /v1/group-holds`, `DELETE /v1/group-holds/{id}`.
            units_to_sell (bool | Unset): On `GET /v1/listings/{id}`: Repull writes units to sell for this listing — `PUT
                /v1/availability/{propertyId}` `availableUnits` above 1. True for a multi-unit listing no PMS owns (a
                Booking.com room with several rooms, a room type created through Repull, an Airbnb multi-unit listing turned on
                with `PATCH /v1/listings/{id}` `unitCount`). False for a hotel PMS room type (`409 managed_by_pms`) and for a
                listing whose units only Airbnb counts.
            notes (str | Unset):
     """

    provider: None | str | Unset = UNSET
    unit_blocks: bool | Unset = UNSET
    unit_block_holds: bool | Unset = UNSET
    group_holds: bool | Unset = UNSET
    units_to_sell: bool | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        unit_blocks = self.unit_blocks

        unit_block_holds = self.unit_block_holds

        group_holds = self.group_holds

        units_to_sell = self.units_to_sell

        notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if provider is not UNSET:
            field_dict["provider"] = provider
        if unit_blocks is not UNSET:
            field_dict["unitBlocks"] = unit_blocks
        if unit_block_holds is not UNSET:
            field_dict["unitBlockHolds"] = unit_block_holds
        if group_holds is not UNSET:
            field_dict["groupHolds"] = group_holds
        if units_to_sell is not UNSET:
            field_dict["unitsToSell"] = units_to_sell
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))


        unit_blocks = d.pop("unitBlocks", UNSET)

        unit_block_holds = d.pop("unitBlockHolds", UNSET)

        group_holds = d.pop("groupHolds", UNSET)

        units_to_sell = d.pop("unitsToSell", UNSET)

        notes = d.pop("notes", UNSET)

        inventory_capabilities = cls(
            provider=provider,
            unit_blocks=unit_blocks,
            unit_block_holds=unit_block_holds,
            group_holds=group_holds,
            units_to_sell=units_to_sell,
            notes=notes,
        )


        inventory_capabilities.additional_properties = d
        return inventory_capabilities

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
