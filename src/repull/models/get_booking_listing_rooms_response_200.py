from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_booking_listing_rooms_response_200_booking import GetBookingListingRoomsResponse200Booking
  from ..models.get_booking_listing_rooms_response_200_data_item import GetBookingListingRoomsResponse200DataItem
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetBookingListingRoomsResponse200")



@_attrs_define
class GetBookingListingRoomsResponse200:
    """ 
        Attributes:
            data (list[GetBookingListingRoomsResponse200DataItem] | Unset):
            booking (GetBookingListingRoomsResponse200Booking | Unset): Which Booking.com property and room the call acted
                on.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    data: list[GetBookingListingRoomsResponse200DataItem] | Unset = UNSET
    booking: GetBookingListingRoomsResponse200Booking | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_booking_listing_rooms_response_200_booking import GetBookingListingRoomsResponse200Booking
        from ..models.get_booking_listing_rooms_response_200_data_item import GetBookingListingRoomsResponse200DataItem
        from ..models.import_notice import ImportNotice
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if booking is not UNSET:
            field_dict["booking"] = booking
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_booking_listing_rooms_response_200_booking import GetBookingListingRoomsResponse200Booking
        from ..models.get_booking_listing_rooms_response_200_data_item import GetBookingListingRoomsResponse200DataItem
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[GetBookingListingRoomsResponse200DataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = GetBookingListingRoomsResponse200DataItem.from_dict(data_item_data)



                data.append(data_item)


        _booking = d.pop("booking", UNSET)
        booking: GetBookingListingRoomsResponse200Booking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = GetBookingListingRoomsResponse200Booking.from_dict(_booking)




        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_booking_listing_rooms_response_200 = cls(
            data=data,
            booking=booking,
            import_notice=import_notice,
        )


        get_booking_listing_rooms_response_200.additional_properties = d
        return get_booking_listing_rooms_response_200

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
