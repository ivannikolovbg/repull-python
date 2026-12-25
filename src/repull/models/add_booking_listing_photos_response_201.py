from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.add_booking_listing_photos_response_201_booking import AddBookingListingPhotosResponse201Booking
  from ..models.add_booking_listing_photos_response_201_data import AddBookingListingPhotosResponse201Data





T = TypeVar("T", bound="AddBookingListingPhotosResponse201")



@_attrs_define
class AddBookingListingPhotosResponse201:
    """ 
        Attributes:
            data (AddBookingListingPhotosResponse201Data | Unset):
            note (str | Unset):
            booking (AddBookingListingPhotosResponse201Booking | Unset): Which Booking.com property and room the call acted
                on.
     """

    data: AddBookingListingPhotosResponse201Data | Unset = UNSET
    note: str | Unset = UNSET
    booking: AddBookingListingPhotosResponse201Booking | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.add_booking_listing_photos_response_201_booking import AddBookingListingPhotosResponse201Booking
        from ..models.add_booking_listing_photos_response_201_data import AddBookingListingPhotosResponse201Data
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
        from ..models.add_booking_listing_photos_response_201_booking import AddBookingListingPhotosResponse201Booking
        from ..models.add_booking_listing_photos_response_201_data import AddBookingListingPhotosResponse201Data
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: AddBookingListingPhotosResponse201Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = AddBookingListingPhotosResponse201Data.from_dict(_data)




        note = d.pop("note", UNSET)

        _booking = d.pop("booking", UNSET)
        booking: AddBookingListingPhotosResponse201Booking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = AddBookingListingPhotosResponse201Booking.from_dict(_booking)




        add_booking_listing_photos_response_201 = cls(
            data=data,
            note=note,
            booking=booking,
        )


        add_booking_listing_photos_response_201.additional_properties = d
        return add_booking_listing_photos_response_201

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
