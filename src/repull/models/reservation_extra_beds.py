from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_extra_beds_charge_type_0 import ReservationExtraBedsChargeType0





T = TypeVar("T", bound="ReservationExtraBeds")



@_attrs_define
class ReservationExtraBeds:
    """ Extra beds booked with the stay.

        Attributes:
            count (int): Number of extra beds booked. Example: 1.
            charge (None | ReservationExtraBedsChargeType0): What the extra beds cost for the whole stay. `null` when the
                channel did not state a charge.
     """

    count: int
    charge: None | ReservationExtraBedsChargeType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_extra_beds_charge_type_0 import ReservationExtraBedsChargeType0
        count = self.count

        charge: dict[str, Any] | None
        if isinstance(self.charge, ReservationExtraBedsChargeType0):
            charge = self.charge.to_dict()
        else:
            charge = self.charge


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "count": count,
            "charge": charge,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_extra_beds_charge_type_0 import ReservationExtraBedsChargeType0
        d = dict(src_dict)
        count = d.pop("count")

        def _parse_charge(data: object) -> None | ReservationExtraBedsChargeType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                charge_type_0 = ReservationExtraBedsChargeType0.from_dict(data)



                return charge_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationExtraBedsChargeType0, data)

        charge = _parse_charge(d.pop("charge"))


        reservation_extra_beds = cls(
            count=count,
            charge=charge,
        )


        reservation_extra_beds.additional_properties = d
        return reservation_extra_beds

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
