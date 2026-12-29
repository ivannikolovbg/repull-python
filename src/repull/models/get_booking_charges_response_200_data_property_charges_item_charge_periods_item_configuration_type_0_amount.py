from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0_amount_mode import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0AmountMode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount")



@_attrs_define
class GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount:
    """ 
        Attributes:
            value (float | Unset): A fixed amount in `currency`, or a percentage when `mode` is `PERCENTAGE`.
            mode (GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0AmountMode | Unset):
            base (list[str] | Unset): What a `PERCENTAGE` is taken of, e.g. `NET_ROOM_PRICE`.
     """

    value: float | Unset = UNSET
    mode: GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0AmountMode | Unset = UNSET
    base: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        value = self.value

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value


        base: list[str] | Unset = UNSET
        if not isinstance(self.base, Unset):
            base = self.base




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if value is not UNSET:
            field_dict["value"] = value
        if mode is not UNSET:
            field_dict["mode"] = mode
        if base is not UNSET:
            field_dict["base"] = base

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0AmountMode | Unset
        if isinstance(_mode,  Unset):
            mode = UNSET
        else:
            mode = GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0AmountMode(_mode)




        base = cast(list[str], d.pop("base", UNSET))


        get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0_amount = cls(
            value=value,
            mode=mode,
            base=base,
        )


        get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0_amount.additional_properties = d
        return get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0_amount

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
