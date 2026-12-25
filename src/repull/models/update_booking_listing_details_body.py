from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_details_body_interior_size import UpdateBookingListingDetailsBodyInteriorSize





T = TypeVar("T", bound="UpdateBookingListingDetailsBody")



@_attrs_define
class UpdateBookingListingDetailsBody:
    """ At least one of `interiorSize`, `floors`.

        Attributes:
            interior_size (UpdateBookingListingDetailsBodyInteriorSize | Unset):
            floors (list[int] | Unset):
     """

    interior_size: UpdateBookingListingDetailsBodyInteriorSize | Unset = UNSET
    floors: list[int] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_details_body_interior_size import UpdateBookingListingDetailsBodyInteriorSize
        interior_size: dict[str, Any] | Unset = UNSET
        if not isinstance(self.interior_size, Unset):
            interior_size = self.interior_size.to_dict()

        floors: list[int] | Unset = UNSET
        if not isinstance(self.floors, Unset):
            floors = self.floors




        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if interior_size is not UNSET:
            field_dict["interiorSize"] = interior_size
        if floors is not UNSET:
            field_dict["floors"] = floors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_details_body_interior_size import UpdateBookingListingDetailsBodyInteriorSize
        d = dict(src_dict)
        _interior_size = d.pop("interiorSize", UNSET)
        interior_size: UpdateBookingListingDetailsBodyInteriorSize | Unset
        if isinstance(_interior_size,  Unset):
            interior_size = UNSET
        else:
            interior_size = UpdateBookingListingDetailsBodyInteriorSize.from_dict(_interior_size)




        floors = cast(list[int], d.pop("floors", UNSET))


        update_booking_listing_details_body = cls(
            interior_size=interior_size,
            floors=floors,
        )

        return update_booking_listing_details_body

