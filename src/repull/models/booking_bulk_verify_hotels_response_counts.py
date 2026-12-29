from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="BookingBulkVerifyHotelsResponseCounts")



@_attrs_define
class BookingBulkVerifyHotelsResponseCounts:
    """ How many Hotel IDs ended in each status.

        Attributes:
            claimed (int):  Example: 2.
            awaiting_designation (int):  Example: 1.
            property_already_connected (int):  Example: 1.
            not_found (int):
            invalid_format (int):
            error (int):
     """

    claimed: int
    awaiting_designation: int
    property_already_connected: int
    not_found: int
    invalid_format: int
    error: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        claimed = self.claimed

        awaiting_designation = self.awaiting_designation

        property_already_connected = self.property_already_connected

        not_found = self.not_found

        invalid_format = self.invalid_format

        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "claimed": claimed,
            "awaitingDesignation": awaiting_designation,
            "propertyAlreadyConnected": property_already_connected,
            "notFound": not_found,
            "invalidFormat": invalid_format,
            "error": error,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        claimed = d.pop("claimed")

        awaiting_designation = d.pop("awaitingDesignation")

        property_already_connected = d.pop("propertyAlreadyConnected")

        not_found = d.pop("notFound")

        invalid_format = d.pop("invalidFormat")

        error = d.pop("error")

        booking_bulk_verify_hotels_response_counts = cls(
            claimed=claimed,
            awaiting_designation=awaiting_designation,
            property_already_connected=property_already_connected,
            not_found=not_found,
            invalid_format=invalid_format,
            error=error,
        )


        booking_bulk_verify_hotels_response_counts.additional_properties = d
        return booking_bulk_verify_hotels_response_counts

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
