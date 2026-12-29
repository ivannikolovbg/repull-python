from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_booking_charges_response_200_data_property_charges_item_charge_key import GetBookingChargesResponse200DataPropertyChargesItemChargeKey
  from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItem





T = TypeVar("T", bound="GetBookingChargesResponse200DataPropertyChargesItem")



@_attrs_define
class GetBookingChargesResponse200DataPropertyChargesItem:
    """ 
        Attributes:
            charge_key (GetBookingChargesResponse200DataPropertyChargesItemChargeKey):
            charge_periods (list[GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItem]):
     """

    charge_key: GetBookingChargesResponse200DataPropertyChargesItemChargeKey
    charge_periods: list[GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_key import GetBookingChargesResponse200DataPropertyChargesItemChargeKey
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItem
        charge_key = self.charge_key.to_dict()

        charge_periods = []
        for charge_periods_item_data in self.charge_periods:
            charge_periods_item = charge_periods_item_data.to_dict()
            charge_periods.append(charge_periods_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "chargeKey": charge_key,
            "chargePeriods": charge_periods,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_key import GetBookingChargesResponse200DataPropertyChargesItemChargeKey
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItem
        d = dict(src_dict)
        charge_key = GetBookingChargesResponse200DataPropertyChargesItemChargeKey.from_dict(d.pop("chargeKey"))




        charge_periods = []
        _charge_periods = d.pop("chargePeriods")
        for charge_periods_item_data in (_charge_periods):
            charge_periods_item = GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItem.from_dict(charge_periods_item_data)



            charge_periods.append(charge_periods_item)


        get_booking_charges_response_200_data_property_charges_item = cls(
            charge_key=charge_key,
            charge_periods=charge_periods,
        )


        get_booking_charges_response_200_data_property_charges_item.additional_properties = d
        return get_booking_charges_response_200_data_property_charges_item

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
