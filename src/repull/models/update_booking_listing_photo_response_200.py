from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_photo_response_200_booking import UpdateBookingListingPhotoResponse200Booking
  from ..models.update_booking_listing_photo_response_200_data import UpdateBookingListingPhotoResponse200Data
  from ..models.update_booking_listing_photo_response_200_results import UpdateBookingListingPhotoResponse200Results





T = TypeVar("T", bound="UpdateBookingListingPhotoResponse200")



@_attrs_define
class UpdateBookingListingPhotoResponse200:
    """ 
        Attributes:
            data (UpdateBookingListingPhotoResponse200Data | Unset):
            results (UpdateBookingListingPhotoResponse200Results | Unset):
            errors (list[str] | Unset):
            booking (UpdateBookingListingPhotoResponse200Booking | Unset): Which Booking.com property and room the call
                acted on.
     """

    data: UpdateBookingListingPhotoResponse200Data | Unset = UNSET
    results: UpdateBookingListingPhotoResponse200Results | Unset = UNSET
    errors: list[str] | Unset = UNSET
    booking: UpdateBookingListingPhotoResponse200Booking | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_photo_response_200_booking import UpdateBookingListingPhotoResponse200Booking
        from ..models.update_booking_listing_photo_response_200_data import UpdateBookingListingPhotoResponse200Data
        from ..models.update_booking_listing_photo_response_200_results import UpdateBookingListingPhotoResponse200Results
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        results: dict[str, Any] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = self.results.to_dict()

        errors: list[str] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors



        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if results is not UNSET:
            field_dict["results"] = results
        if errors is not UNSET:
            field_dict["errors"] = errors
        if booking is not UNSET:
            field_dict["booking"] = booking

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_photo_response_200_booking import UpdateBookingListingPhotoResponse200Booking
        from ..models.update_booking_listing_photo_response_200_data import UpdateBookingListingPhotoResponse200Data
        from ..models.update_booking_listing_photo_response_200_results import UpdateBookingListingPhotoResponse200Results
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: UpdateBookingListingPhotoResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = UpdateBookingListingPhotoResponse200Data.from_dict(_data)




        _results = d.pop("results", UNSET)
        results: UpdateBookingListingPhotoResponse200Results | Unset
        if isinstance(_results,  Unset):
            results = UNSET
        else:
            results = UpdateBookingListingPhotoResponse200Results.from_dict(_results)




        errors = cast(list[str], d.pop("errors", UNSET))


        _booking = d.pop("booking", UNSET)
        booking: UpdateBookingListingPhotoResponse200Booking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = UpdateBookingListingPhotoResponse200Booking.from_dict(_booking)




        update_booking_listing_photo_response_200 = cls(
            data=data,
            results=results,
            errors=errors,
            booking=booking,
        )


        update_booking_listing_photo_response_200.additional_properties = d
        return update_booking_listing_photo_response_200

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
