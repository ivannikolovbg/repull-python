from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0_amount import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount





T = TypeVar("T", bound="GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0")



@_attrs_define
class GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0:
    """ 
        Attributes:
            amount (GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount | Unset):
            child_ages (list[Any] | Unset):
            excluded (bool | Unset): True when the charge is not included in the room price.
     """

    amount: GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount | Unset = UNSET
    child_ages: list[Any] | Unset = UNSET
    excluded: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0_amount import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount
        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        child_ages: list[Any] | Unset = UNSET
        if not isinstance(self.child_ages, Unset):
            child_ages = self.child_ages



        excluded = self.excluded


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if amount is not UNSET:
            field_dict["amount"] = amount
        if child_ages is not UNSET:
            field_dict["childAges"] = child_ages
        if excluded is not UNSET:
            field_dict["excluded"] = excluded

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0_amount import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount
        d = dict(src_dict)
        _amount = d.pop("amount", UNSET)
        amount: GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount | Unset
        if isinstance(_amount,  Unset):
            amount = UNSET
        else:
            amount = GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0Amount.from_dict(_amount)




        child_ages = cast(list[Any], d.pop("childAges", UNSET))


        excluded = d.pop("excluded", UNSET)

        get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0 = cls(
            amount=amount,
            child_ages=child_ages,
            excluded=excluded,
        )


        get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0.additional_properties = d
        return get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0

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
