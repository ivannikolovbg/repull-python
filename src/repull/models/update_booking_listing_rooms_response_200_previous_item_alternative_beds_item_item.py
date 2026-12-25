from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem")



@_attrs_define
class UpdateBookingListingRoomsResponse200PreviousItemAlternativeBedsItemItem:
    """ 
        Attributes:
            type_ (None | str | Unset): The bed in Airbnb's words (the listing's vocabulary): single_bed, double_bed,
                queen_bed, king_bed, bunk_bed, sofa_bed, futon. Example: queen_bed.
            quantity (int | Unset):  Example: 1.
            bed_type_id (str | Unset): Booking.com bed type id. Example: 6.
            booking_type (None | str | Unset): Booking.com's name: single_bed, double_bed, large_bed (King size, 151-180
                cm), extra_large_double_bed (Super-king, 181-210 cm), bunk_bed, sofa_bed, futon_mat, double_bunk_bed. Example:
                large_bed.
     """

    type_: None | str | Unset = UNSET
    quantity: int | Unset = UNSET
    bed_type_id: str | Unset = UNSET
    booking_type: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        quantity = self.quantity

        bed_type_id = self.bed_type_id

        booking_type: None | str | Unset
        if isinstance(self.booking_type, Unset):
            booking_type = UNSET
        else:
            booking_type = self.booking_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if bed_type_id is not UNSET:
            field_dict["bedTypeId"] = bed_type_id
        if booking_type is not UNSET:
            field_dict["bookingType"] = booking_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        quantity = d.pop("quantity", UNSET)

        bed_type_id = d.pop("bedTypeId", UNSET)

        def _parse_booking_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        booking_type = _parse_booking_type(d.pop("bookingType", UNSET))


        update_booking_listing_rooms_response_200_previous_item_alternative_beds_item_item = cls(
            type_=type_,
            quantity=quantity,
            bed_type_id=bed_type_id,
            booking_type=booking_type,
        )


        update_booking_listing_rooms_response_200_previous_item_alternative_beds_item_item.additional_properties = d
        return update_booking_listing_rooms_response_200_previous_item_alternative_beds_item_item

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
