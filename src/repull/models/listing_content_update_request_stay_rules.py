from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListingContentUpdateRequestStayRules")



@_attrs_define
class ListingContentUpdateRequestStayRules:
    """ Booking rules other than the minimum stay. Only the fields you send are written; `null` clears one. Sent to Airbnb
    as its availability rules by the next Airbnb publish.

        Attributes:
            max_nights (int | None | Unset): Longest stay, in nights. Example: 90.
            booking_window_days (int | None | Unset): How many days ahead a stay can be booked. Example: 365.
            preparation_days (int | None | Unset): Nights blocked before and after each stay. Example: 1.
            advance_notice_hours (int | None | Unset): Hours of notice a guest must give before check-in. Example: 24.
            allow_request_to_book (bool | None | Unset): Whether guests may still request a stay inside the notice window.
                Sent to Airbnb together with `advanceNoticeHours`, so set that too. Example: True.
     """

    max_nights: int | None | Unset = UNSET
    booking_window_days: int | None | Unset = UNSET
    preparation_days: int | None | Unset = UNSET
    advance_notice_hours: int | None | Unset = UNSET
    allow_request_to_book: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        max_nights: int | None | Unset
        if isinstance(self.max_nights, Unset):
            max_nights = UNSET
        else:
            max_nights = self.max_nights

        booking_window_days: int | None | Unset
        if isinstance(self.booking_window_days, Unset):
            booking_window_days = UNSET
        else:
            booking_window_days = self.booking_window_days

        preparation_days: int | None | Unset
        if isinstance(self.preparation_days, Unset):
            preparation_days = UNSET
        else:
            preparation_days = self.preparation_days

        advance_notice_hours: int | None | Unset
        if isinstance(self.advance_notice_hours, Unset):
            advance_notice_hours = UNSET
        else:
            advance_notice_hours = self.advance_notice_hours

        allow_request_to_book: bool | None | Unset
        if isinstance(self.allow_request_to_book, Unset):
            allow_request_to_book = UNSET
        else:
            allow_request_to_book = self.allow_request_to_book


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if max_nights is not UNSET:
            field_dict["maxNights"] = max_nights
        if booking_window_days is not UNSET:
            field_dict["bookingWindowDays"] = booking_window_days
        if preparation_days is not UNSET:
            field_dict["preparationDays"] = preparation_days
        if advance_notice_hours is not UNSET:
            field_dict["advanceNoticeHours"] = advance_notice_hours
        if allow_request_to_book is not UNSET:
            field_dict["allowRequestToBook"] = allow_request_to_book

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_max_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_nights = _parse_max_nights(d.pop("maxNights", UNSET))


        def _parse_booking_window_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booking_window_days = _parse_booking_window_days(d.pop("bookingWindowDays", UNSET))


        def _parse_preparation_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        preparation_days = _parse_preparation_days(d.pop("preparationDays", UNSET))


        def _parse_advance_notice_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        advance_notice_hours = _parse_advance_notice_hours(d.pop("advanceNoticeHours", UNSET))


        def _parse_allow_request_to_book(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_request_to_book = _parse_allow_request_to_book(d.pop("allowRequestToBook", UNSET))


        listing_content_update_request_stay_rules = cls(
            max_nights=max_nights,
            booking_window_days=booking_window_days,
            preparation_days=preparation_days,
            advance_notice_hours=advance_notice_hours,
            allow_request_to_book=allow_request_to_book,
        )


        listing_content_update_request_stay_rules.additional_properties = d
        return listing_content_update_request_stay_rules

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
