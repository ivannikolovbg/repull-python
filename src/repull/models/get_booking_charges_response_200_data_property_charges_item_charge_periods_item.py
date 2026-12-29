from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_applicable import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemApplicable
  from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0 import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0





T = TypeVar("T", bound="GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItem")



@_attrs_define
class GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItem:
    """ 
        Attributes:
            applicable (GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemApplicable | Unset):
            configuration (GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0 | None |
                Unset):
     """

    applicable: GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemApplicable | Unset = UNSET
    configuration: GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_applicable import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemApplicable
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0 import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0
        applicable: dict[str, Any] | Unset = UNSET
        if not isinstance(self.applicable, Unset):
            applicable = self.applicable.to_dict()

        configuration: dict[str, Any] | None | Unset
        if isinstance(self.configuration, Unset):
            configuration = UNSET
        elif isinstance(self.configuration, GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0):
            configuration = self.configuration.to_dict()
        else:
            configuration = self.configuration


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if applicable is not UNSET:
            field_dict["applicable"] = applicable
        if configuration is not UNSET:
            field_dict["configuration"] = configuration

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_applicable import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemApplicable
        from ..models.get_booking_charges_response_200_data_property_charges_item_charge_periods_item_configuration_type_0 import GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0
        d = dict(src_dict)
        _applicable = d.pop("applicable", UNSET)
        applicable: GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemApplicable | Unset
        if isinstance(_applicable,  Unset):
            applicable = UNSET
        else:
            applicable = GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemApplicable.from_dict(_applicable)




        def _parse_configuration(data: object) -> GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                configuration_type_0 = GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0.from_dict(data)



                return configuration_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0 | None | Unset, data)

        configuration = _parse_configuration(d.pop("configuration", UNSET))


        get_booking_charges_response_200_data_property_charges_item_charge_periods_item = cls(
            applicable=applicable,
            configuration=configuration,
        )


        get_booking_charges_response_200_data_property_charges_item_charge_periods_item.additional_properties = d
        return get_booking_charges_response_200_data_property_charges_item_charge_periods_item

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
