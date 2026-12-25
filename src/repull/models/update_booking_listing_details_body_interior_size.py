from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_booking_listing_details_body_interior_size_unit import UpdateBookingListingDetailsBodyInteriorSizeUnit






T = TypeVar("T", bound="UpdateBookingListingDetailsBodyInteriorSize")



@_attrs_define
class UpdateBookingListingDetailsBodyInteriorSize:
    """ 
        Attributes:
            value (float):
            unit (UpdateBookingListingDetailsBodyInteriorSizeUnit):
     """

    value: float
    unit: UpdateBookingListingDetailsBodyInteriorSizeUnit





    def to_dict(self) -> dict[str, Any]:
        value = self.value

        unit = self.unit.value


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "value": value,
            "unit": unit,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        unit = UpdateBookingListingDetailsBodyInteriorSizeUnit(d.pop("unit"))




        update_booking_listing_details_body_interior_size = cls(
            value=value,
            unit=unit,
        )

        return update_booking_listing_details_body_interior_size

