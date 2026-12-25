from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_booking_listing_details_response_200_changed_item import UpdateBookingListingDetailsResponse200ChangedItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_details_response_200_booking import UpdateBookingListingDetailsResponse200Booking
  from ..models.update_booking_listing_details_response_200_data import UpdateBookingListingDetailsResponse200Data
  from ..models.update_booking_listing_details_response_200_errors_type_0 import UpdateBookingListingDetailsResponse200ErrorsType0
  from ..models.update_booking_listing_details_response_200_previous import UpdateBookingListingDetailsResponse200Previous





T = TypeVar("T", bound="UpdateBookingListingDetailsResponse200")



@_attrs_define
class UpdateBookingListingDetailsResponse200:
    """ 
        Attributes:
            data (UpdateBookingListingDetailsResponse200Data | Unset):
            changed (list[UpdateBookingListingDetailsResponse200ChangedItem] | Unset):
            errors (None | Unset | UpdateBookingListingDetailsResponse200ErrorsType0):
            previous (UpdateBookingListingDetailsResponse200Previous | Unset):
            stored_on_listing_id (None | str | Unset):
            booking (UpdateBookingListingDetailsResponse200Booking | Unset): Which Booking.com property and room the call
                acted on.
     """

    data: UpdateBookingListingDetailsResponse200Data | Unset = UNSET
    changed: list[UpdateBookingListingDetailsResponse200ChangedItem] | Unset = UNSET
    errors: None | Unset | UpdateBookingListingDetailsResponse200ErrorsType0 = UNSET
    previous: UpdateBookingListingDetailsResponse200Previous | Unset = UNSET
    stored_on_listing_id: None | str | Unset = UNSET
    booking: UpdateBookingListingDetailsResponse200Booking | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_details_response_200_booking import UpdateBookingListingDetailsResponse200Booking
        from ..models.update_booking_listing_details_response_200_data import UpdateBookingListingDetailsResponse200Data
        from ..models.update_booking_listing_details_response_200_errors_type_0 import UpdateBookingListingDetailsResponse200ErrorsType0
        from ..models.update_booking_listing_details_response_200_previous import UpdateBookingListingDetailsResponse200Previous
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        changed: list[str] | Unset = UNSET
        if not isinstance(self.changed, Unset):
            changed = []
            for changed_item_data in self.changed:
                changed_item = changed_item_data.value
                changed.append(changed_item)



        errors: dict[str, Any] | None | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, UpdateBookingListingDetailsResponse200ErrorsType0):
            errors = self.errors.to_dict()
        else:
            errors = self.errors

        previous: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous, Unset):
            previous = self.previous.to_dict()

        stored_on_listing_id: None | str | Unset
        if isinstance(self.stored_on_listing_id, Unset):
            stored_on_listing_id = UNSET
        else:
            stored_on_listing_id = self.stored_on_listing_id

        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if changed is not UNSET:
            field_dict["changed"] = changed
        if errors is not UNSET:
            field_dict["errors"] = errors
        if previous is not UNSET:
            field_dict["previous"] = previous
        if stored_on_listing_id is not UNSET:
            field_dict["storedOnListingId"] = stored_on_listing_id
        if booking is not UNSET:
            field_dict["booking"] = booking

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_details_response_200_booking import UpdateBookingListingDetailsResponse200Booking
        from ..models.update_booking_listing_details_response_200_data import UpdateBookingListingDetailsResponse200Data
        from ..models.update_booking_listing_details_response_200_errors_type_0 import UpdateBookingListingDetailsResponse200ErrorsType0
        from ..models.update_booking_listing_details_response_200_previous import UpdateBookingListingDetailsResponse200Previous
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: UpdateBookingListingDetailsResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = UpdateBookingListingDetailsResponse200Data.from_dict(_data)




        _changed = d.pop("changed", UNSET)
        changed: list[UpdateBookingListingDetailsResponse200ChangedItem] | Unset = UNSET
        if _changed is not UNSET:
            changed = []
            for changed_item_data in _changed:
                changed_item = UpdateBookingListingDetailsResponse200ChangedItem(changed_item_data)



                changed.append(changed_item)


        def _parse_errors(data: object) -> None | Unset | UpdateBookingListingDetailsResponse200ErrorsType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                errors_type_0 = UpdateBookingListingDetailsResponse200ErrorsType0.from_dict(data)



                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateBookingListingDetailsResponse200ErrorsType0, data)

        errors = _parse_errors(d.pop("errors", UNSET))


        _previous = d.pop("previous", UNSET)
        previous: UpdateBookingListingDetailsResponse200Previous | Unset
        if isinstance(_previous,  Unset):
            previous = UNSET
        else:
            previous = UpdateBookingListingDetailsResponse200Previous.from_dict(_previous)




        def _parse_stored_on_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stored_on_listing_id = _parse_stored_on_listing_id(d.pop("storedOnListingId", UNSET))


        _booking = d.pop("booking", UNSET)
        booking: UpdateBookingListingDetailsResponse200Booking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = UpdateBookingListingDetailsResponse200Booking.from_dict(_booking)




        update_booking_listing_details_response_200 = cls(
            data=data,
            changed=changed,
            errors=errors,
            previous=previous,
            stored_on_listing_id=stored_on_listing_id,
            booking=booking,
        )


        update_booking_listing_details_response_200.additional_properties = d
        return update_booking_listing_details_response_200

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
