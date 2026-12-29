from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_airbnb_booking_settings_response_200_data_booking_mode import GetAirbnbBookingSettingsResponse200DataBookingMode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_airbnb_booking_settings_response_200_data_advance_notice import GetAirbnbBookingSettingsResponse200DataAdvanceNotice
  from ..models.get_airbnb_booking_settings_response_200_data_booking_window import GetAirbnbBookingSettingsResponse200DataBookingWindow
  from ..models.get_airbnb_booking_settings_response_200_data_cancellation import GetAirbnbBookingSettingsResponse200DataCancellation
  from ..models.get_airbnb_booking_settings_response_200_data_check_in import GetAirbnbBookingSettingsResponse200DataCheckIn
  from ..models.get_airbnb_booking_settings_response_200_data_check_out import GetAirbnbBookingSettingsResponse200DataCheckOut
  from ..models.get_airbnb_booking_settings_response_200_data_guest_controls import GetAirbnbBookingSettingsResponse200DataGuestControls
  from ..models.get_airbnb_booking_settings_response_200_data_instant_book import GetAirbnbBookingSettingsResponse200DataInstantBook
  from ..models.get_airbnb_booking_settings_response_200_data_preparation_time import GetAirbnbBookingSettingsResponse200DataPreparationTime





T = TypeVar("T", bound="GetAirbnbBookingSettingsResponse200Data")



@_attrs_define
class GetAirbnbBookingSettingsResponse200Data:
    """ 
        Attributes:
            booking_mode (GetAirbnbBookingSettingsResponse200DataBookingMode | Unset): Derived from `instantBook`.
                `request_to_book` means every booking needs the host to approve it.
            instant_book (GetAirbnbBookingSettingsResponse200DataInstantBook | Unset): Instant Book state. All three fields
                describe ONE Airbnb value, `instant_booking_allowed_category`.
            check_in (GetAirbnbBookingSettingsResponse200DataCheckIn | Unset): Check-in window as hours of the day, or
                `FLEXIBLE`.
            check_out (GetAirbnbBookingSettingsResponse200DataCheckOut | Unset):
            advance_notice (GetAirbnbBookingSettingsResponse200DataAdvanceNotice | Unset): How much notice a booking needs.
            preparation_time (GetAirbnbBookingSettingsResponse200DataPreparationTime | Unset): Airbnb's `turnover_days` —
                nights blocked between two stays.
            booking_window (GetAirbnbBookingSettingsResponse200DataBookingWindow | Unset): How far ahead guests may book.
            cancellation (GetAirbnbBookingSettingsResponse200DataCancellation | Unset):
            guest_controls (GetAirbnbBookingSettingsResponse200DataGuestControls | Unset): Airbnb's guest controls. Write
                them with `guestControls` on `PUT …/booking-settings`. `null` for a switch Airbnb has not reported.
            airbnb_property_id (None | str | Unset): The Airbnb property this listing is grouped into (B&B and serviced-
                apartment listings sharing a host and an address), else `null`. For a grouped listing the property owns check-
                in/out, Instant Book and the cancellation policy, and they are the same for every room. Example: 900001.
            property_fields (list[str] | Unset): The fields read live from the Airbnb property (grouped listings only), e.g.
                `checkIn`, `instantBook`, `cancellation.shortStayPolicy`. Empty when the listing is not grouped, or when the
                property could not be read and the stored copy is shown.
     """

    booking_mode: GetAirbnbBookingSettingsResponse200DataBookingMode | Unset = UNSET
    instant_book: GetAirbnbBookingSettingsResponse200DataInstantBook | Unset = UNSET
    check_in: GetAirbnbBookingSettingsResponse200DataCheckIn | Unset = UNSET
    check_out: GetAirbnbBookingSettingsResponse200DataCheckOut | Unset = UNSET
    advance_notice: GetAirbnbBookingSettingsResponse200DataAdvanceNotice | Unset = UNSET
    preparation_time: GetAirbnbBookingSettingsResponse200DataPreparationTime | Unset = UNSET
    booking_window: GetAirbnbBookingSettingsResponse200DataBookingWindow | Unset = UNSET
    cancellation: GetAirbnbBookingSettingsResponse200DataCancellation | Unset = UNSET
    guest_controls: GetAirbnbBookingSettingsResponse200DataGuestControls | Unset = UNSET
    airbnb_property_id: None | str | Unset = UNSET
    property_fields: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_airbnb_booking_settings_response_200_data_advance_notice import GetAirbnbBookingSettingsResponse200DataAdvanceNotice
        from ..models.get_airbnb_booking_settings_response_200_data_booking_window import GetAirbnbBookingSettingsResponse200DataBookingWindow
        from ..models.get_airbnb_booking_settings_response_200_data_cancellation import GetAirbnbBookingSettingsResponse200DataCancellation
        from ..models.get_airbnb_booking_settings_response_200_data_check_in import GetAirbnbBookingSettingsResponse200DataCheckIn
        from ..models.get_airbnb_booking_settings_response_200_data_check_out import GetAirbnbBookingSettingsResponse200DataCheckOut
        from ..models.get_airbnb_booking_settings_response_200_data_guest_controls import GetAirbnbBookingSettingsResponse200DataGuestControls
        from ..models.get_airbnb_booking_settings_response_200_data_instant_book import GetAirbnbBookingSettingsResponse200DataInstantBook
        from ..models.get_airbnb_booking_settings_response_200_data_preparation_time import GetAirbnbBookingSettingsResponse200DataPreparationTime
        booking_mode: str | Unset = UNSET
        if not isinstance(self.booking_mode, Unset):
            booking_mode = self.booking_mode.value


        instant_book: dict[str, Any] | Unset = UNSET
        if not isinstance(self.instant_book, Unset):
            instant_book = self.instant_book.to_dict()

        check_in: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in, Unset):
            check_in = self.check_in.to_dict()

        check_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_out, Unset):
            check_out = self.check_out.to_dict()

        advance_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advance_notice, Unset):
            advance_notice = self.advance_notice.to_dict()

        preparation_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.preparation_time, Unset):
            preparation_time = self.preparation_time.to_dict()

        booking_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking_window, Unset):
            booking_window = self.booking_window.to_dict()

        cancellation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cancellation, Unset):
            cancellation = self.cancellation.to_dict()

        guest_controls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.guest_controls, Unset):
            guest_controls = self.guest_controls.to_dict()

        airbnb_property_id: None | str | Unset
        if isinstance(self.airbnb_property_id, Unset):
            airbnb_property_id = UNSET
        else:
            airbnb_property_id = self.airbnb_property_id

        property_fields: list[str] | Unset = UNSET
        if not isinstance(self.property_fields, Unset):
            property_fields = self.property_fields




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if booking_mode is not UNSET:
            field_dict["bookingMode"] = booking_mode
        if instant_book is not UNSET:
            field_dict["instantBook"] = instant_book
        if check_in is not UNSET:
            field_dict["checkIn"] = check_in
        if check_out is not UNSET:
            field_dict["checkOut"] = check_out
        if advance_notice is not UNSET:
            field_dict["advanceNotice"] = advance_notice
        if preparation_time is not UNSET:
            field_dict["preparationTime"] = preparation_time
        if booking_window is not UNSET:
            field_dict["bookingWindow"] = booking_window
        if cancellation is not UNSET:
            field_dict["cancellation"] = cancellation
        if guest_controls is not UNSET:
            field_dict["guestControls"] = guest_controls
        if airbnb_property_id is not UNSET:
            field_dict["airbnbPropertyId"] = airbnb_property_id
        if property_fields is not UNSET:
            field_dict["propertyFields"] = property_fields

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_airbnb_booking_settings_response_200_data_advance_notice import GetAirbnbBookingSettingsResponse200DataAdvanceNotice
        from ..models.get_airbnb_booking_settings_response_200_data_booking_window import GetAirbnbBookingSettingsResponse200DataBookingWindow
        from ..models.get_airbnb_booking_settings_response_200_data_cancellation import GetAirbnbBookingSettingsResponse200DataCancellation
        from ..models.get_airbnb_booking_settings_response_200_data_check_in import GetAirbnbBookingSettingsResponse200DataCheckIn
        from ..models.get_airbnb_booking_settings_response_200_data_check_out import GetAirbnbBookingSettingsResponse200DataCheckOut
        from ..models.get_airbnb_booking_settings_response_200_data_guest_controls import GetAirbnbBookingSettingsResponse200DataGuestControls
        from ..models.get_airbnb_booking_settings_response_200_data_instant_book import GetAirbnbBookingSettingsResponse200DataInstantBook
        from ..models.get_airbnb_booking_settings_response_200_data_preparation_time import GetAirbnbBookingSettingsResponse200DataPreparationTime
        d = dict(src_dict)
        _booking_mode = d.pop("bookingMode", UNSET)
        booking_mode: GetAirbnbBookingSettingsResponse200DataBookingMode | Unset
        if isinstance(_booking_mode,  Unset):
            booking_mode = UNSET
        else:
            booking_mode = GetAirbnbBookingSettingsResponse200DataBookingMode(_booking_mode)




        _instant_book = d.pop("instantBook", UNSET)
        instant_book: GetAirbnbBookingSettingsResponse200DataInstantBook | Unset
        if isinstance(_instant_book,  Unset):
            instant_book = UNSET
        else:
            instant_book = GetAirbnbBookingSettingsResponse200DataInstantBook.from_dict(_instant_book)




        _check_in = d.pop("checkIn", UNSET)
        check_in: GetAirbnbBookingSettingsResponse200DataCheckIn | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = GetAirbnbBookingSettingsResponse200DataCheckIn.from_dict(_check_in)




        _check_out = d.pop("checkOut", UNSET)
        check_out: GetAirbnbBookingSettingsResponse200DataCheckOut | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = GetAirbnbBookingSettingsResponse200DataCheckOut.from_dict(_check_out)




        _advance_notice = d.pop("advanceNotice", UNSET)
        advance_notice: GetAirbnbBookingSettingsResponse200DataAdvanceNotice | Unset
        if isinstance(_advance_notice,  Unset):
            advance_notice = UNSET
        else:
            advance_notice = GetAirbnbBookingSettingsResponse200DataAdvanceNotice.from_dict(_advance_notice)




        _preparation_time = d.pop("preparationTime", UNSET)
        preparation_time: GetAirbnbBookingSettingsResponse200DataPreparationTime | Unset
        if isinstance(_preparation_time,  Unset):
            preparation_time = UNSET
        else:
            preparation_time = GetAirbnbBookingSettingsResponse200DataPreparationTime.from_dict(_preparation_time)




        _booking_window = d.pop("bookingWindow", UNSET)
        booking_window: GetAirbnbBookingSettingsResponse200DataBookingWindow | Unset
        if isinstance(_booking_window,  Unset):
            booking_window = UNSET
        else:
            booking_window = GetAirbnbBookingSettingsResponse200DataBookingWindow.from_dict(_booking_window)




        _cancellation = d.pop("cancellation", UNSET)
        cancellation: GetAirbnbBookingSettingsResponse200DataCancellation | Unset
        if isinstance(_cancellation,  Unset):
            cancellation = UNSET
        else:
            cancellation = GetAirbnbBookingSettingsResponse200DataCancellation.from_dict(_cancellation)




        _guest_controls = d.pop("guestControls", UNSET)
        guest_controls: GetAirbnbBookingSettingsResponse200DataGuestControls | Unset
        if isinstance(_guest_controls,  Unset):
            guest_controls = UNSET
        else:
            guest_controls = GetAirbnbBookingSettingsResponse200DataGuestControls.from_dict(_guest_controls)




        def _parse_airbnb_property_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        airbnb_property_id = _parse_airbnb_property_id(d.pop("airbnbPropertyId", UNSET))


        property_fields = cast(list[str], d.pop("propertyFields", UNSET))


        get_airbnb_booking_settings_response_200_data = cls(
            booking_mode=booking_mode,
            instant_book=instant_book,
            check_in=check_in,
            check_out=check_out,
            advance_notice=advance_notice,
            preparation_time=preparation_time,
            booking_window=booking_window,
            cancellation=cancellation,
            guest_controls=guest_controls,
            airbnb_property_id=airbnb_property_id,
            property_fields=property_fields,
        )


        get_airbnb_booking_settings_response_200_data.additional_properties = d
        return get_airbnb_booking_settings_response_200_data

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
