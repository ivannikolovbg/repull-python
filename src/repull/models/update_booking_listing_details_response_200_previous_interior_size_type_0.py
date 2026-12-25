from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_booking_listing_details_response_200_previous_interior_size_type_0_unit import UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0Unit
from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0")



@_attrs_define
class UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0:
    """ The unit's floor area (Vrbo's `interiorSize`); null when Booking.com has none.

        Attributes:
            value (float | Unset):
            unit (UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0Unit | Unset):
     """

    value: float | Unset = UNSET
    unit: UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0Unit | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        value = self.value

        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if value is not UNSET:
            field_dict["value"] = value
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value", UNSET)

        _unit = d.pop("unit", UNSET)
        unit: UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0Unit | Unset
        if isinstance(_unit,  Unset):
            unit = UNSET
        else:
            unit = UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0Unit(_unit)




        update_booking_listing_details_response_200_previous_interior_size_type_0 = cls(
            value=value,
            unit=unit,
        )


        update_booking_listing_details_response_200_previous_interior_size_type_0.additional_properties = d
        return update_booking_listing_details_response_200_previous_interior_size_type_0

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
