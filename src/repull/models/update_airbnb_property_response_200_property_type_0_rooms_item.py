from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200PropertyType0RoomsItem")



@_attrs_define
class UpdateAirbnbPropertyResponse200PropertyType0RoomsItem:
    """ 
        Attributes:
            listing_id (None | str | Unset): The Repull listing id; null for a room not imported into this workspace.
            airbnb_listing_id (None | str | Unset):
            name (None | str | Unset):
            created_in_property (bool | None | Unset): True for a room created inside the property (it cannot be unlinked).
     """

    listing_id: None | str | Unset = UNSET
    airbnb_listing_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    created_in_property: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        else:
            listing_id = self.listing_id

        airbnb_listing_id: None | str | Unset
        if isinstance(self.airbnb_listing_id, Unset):
            airbnb_listing_id = UNSET
        else:
            airbnb_listing_id = self.airbnb_listing_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        created_in_property: bool | None | Unset
        if isinstance(self.created_in_property, Unset):
            created_in_property = UNSET
        else:
            created_in_property = self.created_in_property


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if airbnb_listing_id is not UNSET:
            field_dict["airbnbListingId"] = airbnb_listing_id
        if name is not UNSET:
            field_dict["name"] = name
        if created_in_property is not UNSET:
            field_dict["createdInProperty"] = created_in_property

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_id = _parse_listing_id(d.pop("listingId", UNSET))


        def _parse_airbnb_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        airbnb_listing_id = _parse_airbnb_listing_id(d.pop("airbnbListingId", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_created_in_property(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        created_in_property = _parse_created_in_property(d.pop("createdInProperty", UNSET))


        update_airbnb_property_response_200_property_type_0_rooms_item = cls(
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            name=name,
            created_in_property=created_in_property,
        )


        update_airbnb_property_response_200_property_type_0_rooms_item.additional_properties = d
        return update_airbnb_property_response_200_property_type_0_rooms_item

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
