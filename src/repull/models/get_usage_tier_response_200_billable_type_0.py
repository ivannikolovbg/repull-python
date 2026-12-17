from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_usage_tier_response_200_billable_type_0_unit import GetUsageTierResponse200BillableType0Unit
from ..types import UNSET, Unset






T = TypeVar("T", bound="GetUsageTierResponse200BillableType0")



@_attrs_define
class GetUsageTierResponse200BillableType0:
    """ What the plan counts today. Billable listings are the active ones (not merged, not hotel shells) across the
    workspace and its sub-workspaces. `null` if it could not be read.

        Attributes:
            unit (GetUsageTierResponse200BillableType0Unit | Unset): Same as `billingUnit`.
            quantity (int | Unset): The billed count in `unit`: `rooms` when billed per room, otherwise `listings`. Example:
                62.
            listings (int | Unset): Billable listings. Example: 62.
            rooms (int | Unset): Rooms across the billable listings. Each listing counts its physical rooms (for example a
                Booking.com room type's number of rooms, or a multi-unit listing's units), at least 1. Example: 109.
     """

    unit: GetUsageTierResponse200BillableType0Unit | Unset = UNSET
    quantity: int | Unset = UNSET
    listings: int | Unset = UNSET
    rooms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.value


        quantity = self.quantity

        listings = self.listings

        rooms = self.rooms


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if unit is not UNSET:
            field_dict["unit"] = unit
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if listings is not UNSET:
            field_dict["listings"] = listings
        if rooms is not UNSET:
            field_dict["rooms"] = rooms

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _unit = d.pop("unit", UNSET)
        unit: GetUsageTierResponse200BillableType0Unit | Unset
        if isinstance(_unit,  Unset):
            unit = UNSET
        else:
            unit = GetUsageTierResponse200BillableType0Unit(_unit)




        quantity = d.pop("quantity", UNSET)

        listings = d.pop("listings", UNSET)

        rooms = d.pop("rooms", UNSET)

        get_usage_tier_response_200_billable_type_0 = cls(
            unit=unit,
            quantity=quantity,
            listings=listings,
            rooms=rooms,
        )


        get_usage_tier_response_200_billable_type_0.additional_properties = d
        return get_usage_tier_response_200_billable_type_0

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
