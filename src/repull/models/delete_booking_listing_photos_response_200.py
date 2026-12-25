from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.delete_booking_listing_photos_response_200_booking import DeleteBookingListingPhotosResponse200Booking
  from ..models.delete_booking_listing_photos_response_200_data import DeleteBookingListingPhotosResponse200Data





T = TypeVar("T", bound="DeleteBookingListingPhotosResponse200")



@_attrs_define
class DeleteBookingListingPhotosResponse200:
    """ 
        Attributes:
            data (DeleteBookingListingPhotosResponse200Data | Unset):
            deleted (bool | Unset): `true` when every photo named was deleted.
            errors (list[str] | Unset):
            booking (DeleteBookingListingPhotosResponse200Booking | Unset): Which Booking.com property and room the call
                acted on.
     """

    data: DeleteBookingListingPhotosResponse200Data | Unset = UNSET
    deleted: bool | Unset = UNSET
    errors: list[str] | Unset = UNSET
    booking: DeleteBookingListingPhotosResponse200Booking | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.delete_booking_listing_photos_response_200_booking import DeleteBookingListingPhotosResponse200Booking
        from ..models.delete_booking_listing_photos_response_200_data import DeleteBookingListingPhotosResponse200Data
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        deleted = self.deleted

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
        if deleted is not UNSET:
            field_dict["deleted"] = deleted
        if errors is not UNSET:
            field_dict["errors"] = errors
        if booking is not UNSET:
            field_dict["booking"] = booking

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delete_booking_listing_photos_response_200_booking import DeleteBookingListingPhotosResponse200Booking
        from ..models.delete_booking_listing_photos_response_200_data import DeleteBookingListingPhotosResponse200Data
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: DeleteBookingListingPhotosResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = DeleteBookingListingPhotosResponse200Data.from_dict(_data)




        deleted = d.pop("deleted", UNSET)

        errors = cast(list[str], d.pop("errors", UNSET))


        _booking = d.pop("booking", UNSET)
        booking: DeleteBookingListingPhotosResponse200Booking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = DeleteBookingListingPhotosResponse200Booking.from_dict(_booking)




        delete_booking_listing_photos_response_200 = cls(
            data=data,
            deleted=deleted,
            errors=errors,
            booking=booking,
        )


        delete_booking_listing_photos_response_200.additional_properties = d
        return delete_booking_listing_photos_response_200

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
