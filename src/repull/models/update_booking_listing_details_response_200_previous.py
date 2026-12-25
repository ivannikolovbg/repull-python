from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_details_response_200_previous_interior_size_type_0 import UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0





T = TypeVar("T", bound="UpdateBookingListingDetailsResponse200Previous")



@_attrs_define
class UpdateBookingListingDetailsResponse200Previous:
    """ 
        Attributes:
            interior_size (None | Unset | UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0): The unit's floor
                area (Vrbo's `interiorSize`); null when Booking.com has none.
            floors (list[int] | Unset): The floors the unit is on (0 = ground floor); empty when Booking.com has none.
            unit_type_id (None | str | Unset): Booking.com unit type of the room.
            unit_name_id (None | str | Unset):
     """

    interior_size: None | Unset | UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0 = UNSET
    floors: list[int] | Unset = UNSET
    unit_type_id: None | str | Unset = UNSET
    unit_name_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_details_response_200_previous_interior_size_type_0 import UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0
        interior_size: dict[str, Any] | None | Unset
        if isinstance(self.interior_size, Unset):
            interior_size = UNSET
        elif isinstance(self.interior_size, UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0):
            interior_size = self.interior_size.to_dict()
        else:
            interior_size = self.interior_size

        floors: list[int] | Unset = UNSET
        if not isinstance(self.floors, Unset):
            floors = self.floors



        unit_type_id: None | str | Unset
        if isinstance(self.unit_type_id, Unset):
            unit_type_id = UNSET
        else:
            unit_type_id = self.unit_type_id

        unit_name_id: None | str | Unset
        if isinstance(self.unit_name_id, Unset):
            unit_name_id = UNSET
        else:
            unit_name_id = self.unit_name_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if interior_size is not UNSET:
            field_dict["interiorSize"] = interior_size
        if floors is not UNSET:
            field_dict["floors"] = floors
        if unit_type_id is not UNSET:
            field_dict["unitTypeId"] = unit_type_id
        if unit_name_id is not UNSET:
            field_dict["unitNameId"] = unit_name_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_details_response_200_previous_interior_size_type_0 import UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0
        d = dict(src_dict)
        def _parse_interior_size(data: object) -> None | Unset | UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                interior_size_type_0 = UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0.from_dict(data)



                return interior_size_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateBookingListingDetailsResponse200PreviousInteriorSizeType0, data)

        interior_size = _parse_interior_size(d.pop("interiorSize", UNSET))


        floors = cast(list[int], d.pop("floors", UNSET))


        def _parse_unit_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_type_id = _parse_unit_type_id(d.pop("unitTypeId", UNSET))


        def _parse_unit_name_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name_id = _parse_unit_name_id(d.pop("unitNameId", UNSET))


        update_booking_listing_details_response_200_previous = cls(
            interior_size=interior_size,
            floors=floors,
            unit_type_id=unit_type_id,
            unit_name_id=unit_name_id,
        )


        update_booking_listing_details_response_200_previous.additional_properties = d
        return update_booking_listing_details_response_200_previous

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
