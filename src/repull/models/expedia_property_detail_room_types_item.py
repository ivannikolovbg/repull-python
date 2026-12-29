from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ExpediaPropertyDetailRoomTypesItem")



@_attrs_define
class ExpediaPropertyDetailRoomTypesItem:
    """ 
        Attributes:
            room_type_id (str | Unset):
            name (None | str | Unset):
            units (int | None | Unset): How many units this room type sells: Partner Central's count for it, or, when
                Partner Central gives none (a room type made in the onboarding wizard shows 0 of its own), the listings mapped
                as its units — what every rates & availability push sells it with. `null` only when neither is known.
            max_occupancy (int | None | Unset):
            rate_plan_id (None | str | Unset): The standalone rate plan rates are pushed to.
            package_rate_plan_id (None | str | Unset):
            listing_ids (list[str] | Unset): Listings mapped as this room type's units.
            rate_source_listing_id (None | str | Unset): The listing whose price the room type sells at; null = the lowest-
                priced free unit each night.
     """

    room_type_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    units: int | None | Unset = UNSET
    max_occupancy: int | None | Unset = UNSET
    rate_plan_id: None | str | Unset = UNSET
    package_rate_plan_id: None | str | Unset = UNSET
    listing_ids: list[str] | Unset = UNSET
    rate_source_listing_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        room_type_id = self.room_type_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        units: int | None | Unset
        if isinstance(self.units, Unset):
            units = UNSET
        else:
            units = self.units

        max_occupancy: int | None | Unset
        if isinstance(self.max_occupancy, Unset):
            max_occupancy = UNSET
        else:
            max_occupancy = self.max_occupancy

        rate_plan_id: None | str | Unset
        if isinstance(self.rate_plan_id, Unset):
            rate_plan_id = UNSET
        else:
            rate_plan_id = self.rate_plan_id

        package_rate_plan_id: None | str | Unset
        if isinstance(self.package_rate_plan_id, Unset):
            package_rate_plan_id = UNSET
        else:
            package_rate_plan_id = self.package_rate_plan_id

        listing_ids: list[str] | Unset = UNSET
        if not isinstance(self.listing_ids, Unset):
            listing_ids = self.listing_ids



        rate_source_listing_id: None | str | Unset
        if isinstance(self.rate_source_listing_id, Unset):
            rate_source_listing_id = UNSET
        else:
            rate_source_listing_id = self.rate_source_listing_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if room_type_id is not UNSET:
            field_dict["roomTypeId"] = room_type_id
        if name is not UNSET:
            field_dict["name"] = name
        if units is not UNSET:
            field_dict["units"] = units
        if max_occupancy is not UNSET:
            field_dict["maxOccupancy"] = max_occupancy
        if rate_plan_id is not UNSET:
            field_dict["ratePlanId"] = rate_plan_id
        if package_rate_plan_id is not UNSET:
            field_dict["packageRatePlanId"] = package_rate_plan_id
        if listing_ids is not UNSET:
            field_dict["listingIds"] = listing_ids
        if rate_source_listing_id is not UNSET:
            field_dict["rateSourceListingId"] = rate_source_listing_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        room_type_id = d.pop("roomTypeId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_units(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        units = _parse_units(d.pop("units", UNSET))


        def _parse_max_occupancy(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_occupancy = _parse_max_occupancy(d.pop("maxOccupancy", UNSET))


        def _parse_rate_plan_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_plan_id = _parse_rate_plan_id(d.pop("ratePlanId", UNSET))


        def _parse_package_rate_plan_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_rate_plan_id = _parse_package_rate_plan_id(d.pop("packageRatePlanId", UNSET))


        listing_ids = cast(list[str], d.pop("listingIds", UNSET))


        def _parse_rate_source_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_source_listing_id = _parse_rate_source_listing_id(d.pop("rateSourceListingId", UNSET))


        expedia_property_detail_room_types_item = cls(
            room_type_id=room_type_id,
            name=name,
            units=units,
            max_occupancy=max_occupancy,
            rate_plan_id=rate_plan_id,
            package_rate_plan_id=package_rate_plan_id,
            listing_ids=listing_ids,
            rate_source_listing_id=rate_source_listing_id,
        )


        expedia_property_detail_room_types_item.additional_properties = d
        return expedia_property_detail_room_types_item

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
