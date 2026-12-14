from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListingActiveResponseMultiUnitAirbnb")



@_attrs_define
class ListingActiveResponseMultiUnitAirbnb:
    """ 
        Attributes:
            listing_id (str | Unset): The Airbnb listing id.
            total_inventory_count (int | Unset): The total units Airbnb now sells on the listing.
            property_external_id (None | str | Unset): The Repull hotel id sent to Airbnb (shared by every multi-unit
                listing of one building); `null` when the listing has no hotel.
     """

    listing_id: str | Unset = UNSET
    total_inventory_count: int | Unset = UNSET
    property_external_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        total_inventory_count = self.total_inventory_count

        property_external_id: None | str | Unset
        if isinstance(self.property_external_id, Unset):
            property_external_id = UNSET
        else:
            property_external_id = self.property_external_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if total_inventory_count is not UNSET:
            field_dict["totalInventoryCount"] = total_inventory_count
        if property_external_id is not UNSET:
            field_dict["propertyExternalId"] = property_external_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        total_inventory_count = d.pop("totalInventoryCount", UNSET)

        def _parse_property_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        property_external_id = _parse_property_external_id(d.pop("propertyExternalId", UNSET))


        listing_active_response_multi_unit_airbnb = cls(
            listing_id=listing_id,
            total_inventory_count=total_inventory_count,
            property_external_id=property_external_id,
        )


        listing_active_response_multi_unit_airbnb.additional_properties = d
        return listing_active_response_multi_unit_airbnb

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
