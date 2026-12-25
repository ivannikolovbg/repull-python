from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateBookingListingRoomsBodyRoomsItemBedsItem")



@_attrs_define
class UpdateBookingListingRoomsBodyRoomsItemBedsItem:
    """ 
        Attributes:
            quantity (int):
            type_ (str | Unset): Airbnb's bed words (single_bed, twin_bed, double_bed, full_bed, queen_bed, king_bed,
                bunk_bed, sofa_bed, couch, futon) or Booking.com's (large_bed, extra_large_double_bed, futon_mat). Send this or
                `bed_type_id`. Example: queen_bed.
            bed_type_id (int | Unset): Booking.com bed type id instead of `type`.
     """

    quantity: int
    type_: str | Unset = UNSET
    bed_type_id: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        quantity = self.quantity

        type_ = self.type_

        bed_type_id = self.bed_type_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "quantity": quantity,
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if bed_type_id is not UNSET:
            field_dict["bed_type_id"] = bed_type_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quantity = d.pop("quantity")

        type_ = d.pop("type", UNSET)

        bed_type_id = d.pop("bed_type_id", UNSET)

        update_booking_listing_rooms_body_rooms_item_beds_item = cls(
            quantity=quantity,
            type_=type_,
            bed_type_id=bed_type_id,
        )

        return update_booking_listing_rooms_body_rooms_item_beds_item

