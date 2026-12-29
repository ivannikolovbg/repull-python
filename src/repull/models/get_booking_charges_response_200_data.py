from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_booking_charges_response_200_data_property_charges_item import GetBookingChargesResponse200DataPropertyChargesItem
  from ..models.get_booking_charges_response_200_data_room_charges_item import GetBookingChargesResponse200DataRoomChargesItem





T = TypeVar("T", bound="GetBookingChargesResponse200Data")



@_attrs_define
class GetBookingChargesResponse200Data:
    """ 
        Attributes:
            property_id (str): The Booking.com property id.
            currency (None | str): ISO 4217 currency of the property on Booking.com, in which every fixed `amount.value` is
                charged. Null when Booking.com has not reported the property's currency to Repull yet. Example: EUR.
            property_charges (list[GetBookingChargesResponse200DataPropertyChargesItem]): Property-level charges.
            room_charges (list[GetBookingChargesResponse200DataRoomChargesItem]): Room-level charges, each with
                Booking.com's room id. Usually empty.
     """

    property_id: str
    currency: None | str
    property_charges: list[GetBookingChargesResponse200DataPropertyChargesItem]
    room_charges: list[GetBookingChargesResponse200DataRoomChargesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_booking_charges_response_200_data_property_charges_item import GetBookingChargesResponse200DataPropertyChargesItem
        from ..models.get_booking_charges_response_200_data_room_charges_item import GetBookingChargesResponse200DataRoomChargesItem
        property_id = self.property_id

        currency: None | str
        currency = self.currency

        property_charges = []
        for property_charges_item_data in self.property_charges:
            property_charges_item = property_charges_item_data.to_dict()
            property_charges.append(property_charges_item)



        room_charges = []
        for room_charges_item_data in self.room_charges:
            room_charges_item = room_charges_item_data.to_dict()
            room_charges.append(room_charges_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "propertyId": property_id,
            "currency": currency,
            "propertyCharges": property_charges,
            "roomCharges": room_charges,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_booking_charges_response_200_data_property_charges_item import GetBookingChargesResponse200DataPropertyChargesItem
        from ..models.get_booking_charges_response_200_data_room_charges_item import GetBookingChargesResponse200DataRoomChargesItem
        d = dict(src_dict)
        property_id = d.pop("propertyId")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))


        property_charges = []
        _property_charges = d.pop("propertyCharges")
        for property_charges_item_data in (_property_charges):
            property_charges_item = GetBookingChargesResponse200DataPropertyChargesItem.from_dict(property_charges_item_data)



            property_charges.append(property_charges_item)


        room_charges = []
        _room_charges = d.pop("roomCharges")
        for room_charges_item_data in (_room_charges):
            room_charges_item = GetBookingChargesResponse200DataRoomChargesItem.from_dict(room_charges_item_data)



            room_charges.append(room_charges_item)


        get_booking_charges_response_200_data = cls(
            property_id=property_id,
            currency=currency,
            property_charges=property_charges,
            room_charges=room_charges,
        )


        get_booking_charges_response_200_data.additional_properties = d
        return get_booking_charges_response_200_data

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
