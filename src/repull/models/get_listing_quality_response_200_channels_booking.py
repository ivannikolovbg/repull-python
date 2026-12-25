from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_quality_response_200_channels_booking_status import GetListingQualityResponse200ChannelsBookingStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_booking_booking import GetListingQualityResponse200ChannelsBookingBooking
  from ..models.get_listing_quality_response_200_channels_booking_data import GetListingQualityResponse200ChannelsBookingData
  from ..models.get_listing_quality_response_200_channels_booking_error import GetListingQualityResponse200ChannelsBookingError





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBooking")



@_attrs_define
class GetListingQualityResponse200ChannelsBooking:
    """ Booking.com: the answer of `GET /v1/channels/booking/listings/{id}/quality`.

        Attributes:
            status (GetListingQualityResponse200ChannelsBookingStatus): `ok`: the rest of the entry is the channel's answer.
                `pending`: the channel's read is still running (`jobId`, `poll`). `unavailable`: the channel could not be read;
                `error` says why.
            data (GetListingQualityResponse200ChannelsBookingData | Unset):
            booking (GetListingQualityResponse200ChannelsBookingBooking | Unset): The Booking.com property and room it was
                read for.
            http_status (int | Unset): `unavailable` only: the status the channel's own route answered with. Example: 422.
            error (GetListingQualityResponse200ChannelsBookingError | Unset): `unavailable` only: the channel route's error,
                verbatim.
     """

    status: GetListingQualityResponse200ChannelsBookingStatus
    data: GetListingQualityResponse200ChannelsBookingData | Unset = UNSET
    booking: GetListingQualityResponse200ChannelsBookingBooking | Unset = UNSET
    http_status: int | Unset = UNSET
    error: GetListingQualityResponse200ChannelsBookingError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_booking_booking import GetListingQualityResponse200ChannelsBookingBooking
        from ..models.get_listing_quality_response_200_channels_booking_data import GetListingQualityResponse200ChannelsBookingData
        from ..models.get_listing_quality_response_200_channels_booking_error import GetListingQualityResponse200ChannelsBookingError
        status = self.status.value

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()

        http_status = self.http_status

        error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
        })
        if data is not UNSET:
            field_dict["data"] = data
        if booking is not UNSET:
            field_dict["booking"] = booking
        if http_status is not UNSET:
            field_dict["httpStatus"] = http_status
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_booking_booking import GetListingQualityResponse200ChannelsBookingBooking
        from ..models.get_listing_quality_response_200_channels_booking_data import GetListingQualityResponse200ChannelsBookingData
        from ..models.get_listing_quality_response_200_channels_booking_error import GetListingQualityResponse200ChannelsBookingError
        d = dict(src_dict)
        status = GetListingQualityResponse200ChannelsBookingStatus(d.pop("status"))




        _data = d.pop("data", UNSET)
        data: GetListingQualityResponse200ChannelsBookingData | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = GetListingQualityResponse200ChannelsBookingData.from_dict(_data)




        _booking = d.pop("booking", UNSET)
        booking: GetListingQualityResponse200ChannelsBookingBooking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = GetListingQualityResponse200ChannelsBookingBooking.from_dict(_booking)




        http_status = d.pop("httpStatus", UNSET)

        _error = d.pop("error", UNSET)
        error: GetListingQualityResponse200ChannelsBookingError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = GetListingQualityResponse200ChannelsBookingError.from_dict(_error)




        get_listing_quality_response_200_channels_booking = cls(
            status=status,
            data=data,
            booking=booking,
            http_status=http_status,
            error=error,
        )


        get_listing_quality_response_200_channels_booking.additional_properties = d
        return get_listing_quality_response_200_channels_booking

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
