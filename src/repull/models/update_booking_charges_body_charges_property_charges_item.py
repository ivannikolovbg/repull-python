from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_booking_charges_body_charges_property_charges_item_charge_key import UpdateBookingChargesBodyChargesPropertyChargesItemChargeKey
  from ..models.update_booking_charges_body_charges_property_charges_item_charge_periods_item import UpdateBookingChargesBodyChargesPropertyChargesItemChargePeriodsItem





T = TypeVar("T", bound="UpdateBookingChargesBodyChargesPropertyChargesItem")



@_attrs_define
class UpdateBookingChargesBodyChargesPropertyChargesItem:
    """ 
        Attributes:
            charge_key (UpdateBookingChargesBodyChargesPropertyChargesItemChargeKey | Unset):
            charge_periods (list[UpdateBookingChargesBodyChargesPropertyChargesItemChargePeriodsItem] | Unset): `{
                applicable: { from }, configuration: { amount: { value, mode, base }, excluded } | null }` — `configuration:
                null` removes the charge for that period.
     """

    charge_key: UpdateBookingChargesBodyChargesPropertyChargesItemChargeKey | Unset = UNSET
    charge_periods: list[UpdateBookingChargesBodyChargesPropertyChargesItemChargePeriodsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_booking_charges_body_charges_property_charges_item_charge_key import UpdateBookingChargesBodyChargesPropertyChargesItemChargeKey
        from ..models.update_booking_charges_body_charges_property_charges_item_charge_periods_item import UpdateBookingChargesBodyChargesPropertyChargesItemChargePeriodsItem
        charge_key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.charge_key, Unset):
            charge_key = self.charge_key.to_dict()

        charge_periods: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.charge_periods, Unset):
            charge_periods = []
            for charge_periods_item_data in self.charge_periods:
                charge_periods_item = charge_periods_item_data.to_dict()
                charge_periods.append(charge_periods_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if charge_key is not UNSET:
            field_dict["charge_key"] = charge_key
        if charge_periods is not UNSET:
            field_dict["charge_periods"] = charge_periods

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_booking_charges_body_charges_property_charges_item_charge_key import UpdateBookingChargesBodyChargesPropertyChargesItemChargeKey
        from ..models.update_booking_charges_body_charges_property_charges_item_charge_periods_item import UpdateBookingChargesBodyChargesPropertyChargesItemChargePeriodsItem
        d = dict(src_dict)
        _charge_key = d.pop("charge_key", UNSET)
        charge_key: UpdateBookingChargesBodyChargesPropertyChargesItemChargeKey | Unset
        if isinstance(_charge_key,  Unset):
            charge_key = UNSET
        else:
            charge_key = UpdateBookingChargesBodyChargesPropertyChargesItemChargeKey.from_dict(_charge_key)




        _charge_periods = d.pop("charge_periods", UNSET)
        charge_periods: list[UpdateBookingChargesBodyChargesPropertyChargesItemChargePeriodsItem] | Unset = UNSET
        if _charge_periods is not UNSET:
            charge_periods = []
            for charge_periods_item_data in _charge_periods:
                charge_periods_item = UpdateBookingChargesBodyChargesPropertyChargesItemChargePeriodsItem.from_dict(charge_periods_item_data)



                charge_periods.append(charge_periods_item)


        update_booking_charges_body_charges_property_charges_item = cls(
            charge_key=charge_key,
            charge_periods=charge_periods,
        )


        update_booking_charges_body_charges_property_charges_item.additional_properties = d
        return update_booking_charges_body_charges_property_charges_item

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
