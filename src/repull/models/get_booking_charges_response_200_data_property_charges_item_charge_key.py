from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetBookingChargesResponse200DataPropertyChargesItemChargeKey")



@_attrs_define
class GetBookingChargesResponse200DataPropertyChargesItemChargeKey:
    """ 
        Attributes:
            type_ (str): Booking.com's charge type, e.g. `CLEANINGFEE`, `VAT`, `CITYTAX`, `PETFEE`, `RESORTFEE`. Example:
                CLEANINGFEE.
            guest_origin (str | Unset):  Example: ANY.
            travel_purpose (str | Unset):  Example: ANY.
     """

    type_: str
    guest_origin: str | Unset = UNSET
    travel_purpose: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        guest_origin = self.guest_origin

        travel_purpose = self.travel_purpose


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if guest_origin is not UNSET:
            field_dict["guestOrigin"] = guest_origin
        if travel_purpose is not UNSET:
            field_dict["travelPurpose"] = travel_purpose

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        guest_origin = d.pop("guestOrigin", UNSET)

        travel_purpose = d.pop("travelPurpose", UNSET)

        get_booking_charges_response_200_data_property_charges_item_charge_key = cls(
            type_=type_,
            guest_origin=guest_origin,
            travel_purpose=travel_purpose,
        )


        get_booking_charges_response_200_data_property_charges_item_charge_key.additional_properties = d
        return get_booking_charges_response_200_data_property_charges_item_charge_key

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
