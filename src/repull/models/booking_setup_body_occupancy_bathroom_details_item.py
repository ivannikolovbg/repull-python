from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_setup_body_occupancy_bathroom_details_item_type import BookingSetupBodyOccupancyBathroomDetailsItemType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingSetupBodyOccupancyBathroomDetailsItem")



@_attrs_define
class BookingSetupBodyOccupancyBathroomDetailsItem:
    """ 
        Attributes:
            type_ (BookingSetupBodyOccupancyBathroomDetailsItemType | Unset):
            location (None | str | Unset):
     """

    type_: BookingSetupBodyOccupancyBathroomDetailsItemType | Unset = UNSET
    location: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value


        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if location is not UNSET:
            field_dict["location"] = location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: BookingSetupBodyOccupancyBathroomDetailsItemType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = BookingSetupBodyOccupancyBathroomDetailsItemType(_type_)




        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))


        booking_setup_body_occupancy_bathroom_details_item = cls(
            type_=type_,
            location=location,
        )


        booking_setup_body_occupancy_bathroom_details_item.additional_properties = d
        return booking_setup_body_occupancy_bathroom_details_item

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
