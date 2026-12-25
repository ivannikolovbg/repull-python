from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.reorder_booking_listing_photos_response_200_booking import ReorderBookingListingPhotosResponse200Booking
  from ..models.reorder_booking_listing_photos_response_200_data import ReorderBookingListingPhotosResponse200Data





T = TypeVar("T", bound="ReorderBookingListingPhotosResponse200")



@_attrs_define
class ReorderBookingListingPhotosResponse200:
    """ 
        Attributes:
            data (ReorderBookingListingPhotosResponse200Data | Unset):
            note (str | Unset):
            booking (ReorderBookingListingPhotosResponse200Booking | Unset): Which Booking.com property and room the call
                acted on.
     """

    data: ReorderBookingListingPhotosResponse200Data | Unset = UNSET
    note: str | Unset = UNSET
    booking: ReorderBookingListingPhotosResponse200Booking | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reorder_booking_listing_photos_response_200_booking import ReorderBookingListingPhotosResponse200Booking
        from ..models.reorder_booking_listing_photos_response_200_data import ReorderBookingListingPhotosResponse200Data
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        note = self.note

        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if note is not UNSET:
            field_dict["note"] = note
        if booking is not UNSET:
            field_dict["booking"] = booking

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reorder_booking_listing_photos_response_200_booking import ReorderBookingListingPhotosResponse200Booking
        from ..models.reorder_booking_listing_photos_response_200_data import ReorderBookingListingPhotosResponse200Data
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: ReorderBookingListingPhotosResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = ReorderBookingListingPhotosResponse200Data.from_dict(_data)




        note = d.pop("note", UNSET)

        _booking = d.pop("booking", UNSET)
        booking: ReorderBookingListingPhotosResponse200Booking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = ReorderBookingListingPhotosResponse200Booking.from_dict(_booking)




        reorder_booking_listing_photos_response_200 = cls(
            data=data,
            note=note,
            booking=booking,
        )


        reorder_booking_listing_photos_response_200.additional_properties = d
        return reorder_booking_listing_photos_response_200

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
