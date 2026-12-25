from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_listing_rooms_response_200_booking import UpdateBookingListingRoomsResponse200Booking
  from ..models.update_booking_listing_rooms_response_200_data_item import UpdateBookingListingRoomsResponse200DataItem
  from ..models.update_booking_listing_rooms_response_200_previous_item import UpdateBookingListingRoomsResponse200PreviousItem





T = TypeVar("T", bound="UpdateBookingListingRoomsResponse200")



@_attrs_define
class UpdateBookingListingRoomsResponse200:
    """ 
        Attributes:
            data (list[UpdateBookingListingRoomsResponse200DataItem] | Unset):
            changed (bool | Unset):
            previous (list[UpdateBookingListingRoomsResponse200PreviousItem] | Unset):
            stored_on_listing_id (None | str | Unset):
            booking (UpdateBookingListingRoomsResponse200Booking | Unset): Which Booking.com property and room the call
                acted on.
     """

    data: list[UpdateBookingListingRoomsResponse200DataItem] | Unset = UNSET
    changed: bool | Unset = UNSET
    previous: list[UpdateBookingListingRoomsResponse200PreviousItem] | Unset = UNSET
    stored_on_listing_id: None | str | Unset = UNSET
    booking: UpdateBookingListingRoomsResponse200Booking | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_listing_rooms_response_200_booking import UpdateBookingListingRoomsResponse200Booking
        from ..models.update_booking_listing_rooms_response_200_data_item import UpdateBookingListingRoomsResponse200DataItem
        from ..models.update_booking_listing_rooms_response_200_previous_item import UpdateBookingListingRoomsResponse200PreviousItem
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        changed = self.changed

        previous: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.previous, Unset):
            previous = []
            for previous_item_data in self.previous:
                previous_item = previous_item_data.to_dict()
                previous.append(previous_item)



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
        if previous is not UNSET:
            field_dict["previous"] = previous
        if stored_on_listing_id is not UNSET:
            field_dict["storedOnListingId"] = stored_on_listing_id
        if booking is not UNSET:
            field_dict["booking"] = booking

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_listing_rooms_response_200_booking import UpdateBookingListingRoomsResponse200Booking
        from ..models.update_booking_listing_rooms_response_200_data_item import UpdateBookingListingRoomsResponse200DataItem
        from ..models.update_booking_listing_rooms_response_200_previous_item import UpdateBookingListingRoomsResponse200PreviousItem
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[UpdateBookingListingRoomsResponse200DataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = UpdateBookingListingRoomsResponse200DataItem.from_dict(data_item_data)



                data.append(data_item)


        changed = d.pop("changed", UNSET)

        _previous = d.pop("previous", UNSET)
        previous: list[UpdateBookingListingRoomsResponse200PreviousItem] | Unset = UNSET
        if _previous is not UNSET:
            previous = []
            for previous_item_data in _previous:
                previous_item = UpdateBookingListingRoomsResponse200PreviousItem.from_dict(previous_item_data)



                previous.append(previous_item)


        def _parse_stored_on_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stored_on_listing_id = _parse_stored_on_listing_id(d.pop("storedOnListingId", UNSET))


        _booking = d.pop("booking", UNSET)
        booking: UpdateBookingListingRoomsResponse200Booking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = UpdateBookingListingRoomsResponse200Booking.from_dict(_booking)




        update_booking_listing_rooms_response_200 = cls(
            data=data,
            changed=changed,
            previous=previous,
            stored_on_listing_id=stored_on_listing_id,
            booking=booking,
        )


        update_booking_listing_rooms_response_200.additional_properties = d
        return update_booking_listing_rooms_response_200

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
