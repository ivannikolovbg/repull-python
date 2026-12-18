from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BookingHostProfileBulkResponseResultsItemErrorsItem")



@_attrs_define
class BookingHostProfileBulkResponseResultsItemErrorsItem:
    """ 
        Attributes:
            step (str | Unset):  Example: messages.aboutHost.sv.
            code (str | Unset):  Example: booking_rejected.
            message (str | Unset): Booking.com's reason, in its words.
            booking_ruid (str | Unset): Booking.com's request id, for Booking.com support.
            upstream_status (int | Unset):
     """

    step: str | Unset = UNSET
    code: str | Unset = UNSET
    message: str | Unset = UNSET
    booking_ruid: str | Unset = UNSET
    upstream_status: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        step = self.step

        code = self.code

        message = self.message

        booking_ruid = self.booking_ruid

        upstream_status = self.upstream_status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if step is not UNSET:
            field_dict["step"] = step
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message
        if booking_ruid is not UNSET:
            field_dict["bookingRuid"] = booking_ruid
        if upstream_status is not UNSET:
            field_dict["upstreamStatus"] = upstream_status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        step = d.pop("step", UNSET)

        code = d.pop("code", UNSET)

        message = d.pop("message", UNSET)

        booking_ruid = d.pop("bookingRuid", UNSET)

        upstream_status = d.pop("upstreamStatus", UNSET)

        booking_host_profile_bulk_response_results_item_errors_item = cls(
            step=step,
            code=code,
            message=message,
            booking_ruid=booking_ruid,
            upstream_status=upstream_status,
        )


        booking_host_profile_bulk_response_results_item_errors_item.additional_properties = d
        return booking_host_profile_bulk_response_results_item_errors_item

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
