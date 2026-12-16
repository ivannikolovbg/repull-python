from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_charges_body_charges_property_charges_item import UpdateBookingChargesBodyChargesPropertyChargesItem
  from ..models.update_booking_charges_body_charges_room_charges_item import UpdateBookingChargesBodyChargesRoomChargesItem





T = TypeVar("T", bound="UpdateBookingChargesBodyCharges")



@_attrs_define
class UpdateBookingChargesBodyCharges:
    """ Charges to set or remove, in Booking.com's Charges API shape. Only the charge types named are changed. A period with
    `configuration: null` removes the charge for that period.

        Attributes:
            property_charges (list[UpdateBookingChargesBodyChargesPropertyChargesItem] | Unset): Property-level charges: `{
                charge_key: { type, guest_origin, travel_purpose }, charge_periods: [{ applicable: { from }, configuration: {
                amount: { value, mode, base }, excluded } | null }] }`.
            room_charges (list[UpdateBookingChargesBodyChargesRoomChargesItem] | Unset): Room-level charges, each with a
                `room_id`. Leave empty to leave room charges alone.
     """

    property_charges: list[UpdateBookingChargesBodyChargesPropertyChargesItem] | Unset = UNSET
    room_charges: list[UpdateBookingChargesBodyChargesRoomChargesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_charges_body_charges_property_charges_item import UpdateBookingChargesBodyChargesPropertyChargesItem
        from ..models.update_booking_charges_body_charges_room_charges_item import UpdateBookingChargesBodyChargesRoomChargesItem
        property_charges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.property_charges, Unset):
            property_charges = []
            for property_charges_item_data in self.property_charges:
                property_charges_item = property_charges_item_data.to_dict()
                property_charges.append(property_charges_item)



        room_charges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.room_charges, Unset):
            room_charges = []
            for room_charges_item_data in self.room_charges:
                room_charges_item = room_charges_item_data.to_dict()
                room_charges.append(room_charges_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_charges is not UNSET:
            field_dict["property_charges"] = property_charges
        if room_charges is not UNSET:
            field_dict["room_charges"] = room_charges

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_charges_body_charges_property_charges_item import UpdateBookingChargesBodyChargesPropertyChargesItem
        from ..models.update_booking_charges_body_charges_room_charges_item import UpdateBookingChargesBodyChargesRoomChargesItem
        d = dict(src_dict)
        _property_charges = d.pop("property_charges", UNSET)
        property_charges: list[UpdateBookingChargesBodyChargesPropertyChargesItem] | Unset = UNSET
        if _property_charges is not UNSET:
            property_charges = []
            for property_charges_item_data in _property_charges:
                property_charges_item = UpdateBookingChargesBodyChargesPropertyChargesItem.from_dict(property_charges_item_data)



                property_charges.append(property_charges_item)


        _room_charges = d.pop("room_charges", UNSET)
        room_charges: list[UpdateBookingChargesBodyChargesRoomChargesItem] | Unset = UNSET
        if _room_charges is not UNSET:
            room_charges = []
            for room_charges_item_data in _room_charges:
                room_charges_item = UpdateBookingChargesBodyChargesRoomChargesItem.from_dict(room_charges_item_data)



                room_charges.append(room_charges_item)


        update_booking_charges_body_charges = cls(
            property_charges=property_charges,
            room_charges=room_charges,
        )


        update_booking_charges_body_charges.additional_properties = d
        return update_booking_charges_body_charges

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
