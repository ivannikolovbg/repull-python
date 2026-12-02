from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.unit_block_create_request_type import UnitBlockCreateRequestType
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.unit_block_create_request_guest import UnitBlockCreateRequestGuest
  from ..models.unit_block_create_request_units_item import UnitBlockCreateRequestUnitsItem





T = TypeVar("T", bound="UnitBlockCreateRequest")



@_attrs_define
class UnitBlockCreateRequest:
    """ 
        Attributes:
            type_ (UnitBlockCreateRequestType):
            start_date (datetime.date):  Example: 2027-03-10.
            end_date (datetime.date): Exclusive, like a checkout date. Example: 2027-03-12.
            units (list[UnitBlockCreateRequestUnitsItem]):
            reason (str | Unset):
            guest (UnitBlockCreateRequestGuest | Unset): `hold` only (required). Cloudbeds requires `email` and `phone`.
            hold_hours (int | Unset): `hold` only (required): how long the units are kept.
     """

    type_: UnitBlockCreateRequestType
    start_date: datetime.date
    end_date: datetime.date
    units: list[UnitBlockCreateRequestUnitsItem]
    reason: str | Unset = UNSET
    guest: UnitBlockCreateRequestGuest | Unset = UNSET
    hold_hours: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.unit_block_create_request_guest import UnitBlockCreateRequestGuest
        from ..models.unit_block_create_request_units_item import UnitBlockCreateRequestUnitsItem
        type_ = self.type_.value

        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()

        units = []
        for units_item_data in self.units:
            units_item = units_item_data.to_dict()
            units.append(units_item)



        reason = self.reason

        guest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.guest, Unset):
            guest = self.guest.to_dict()

        hold_hours = self.hold_hours


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "type": type_,
            "startDate": start_date,
            "endDate": end_date,
            "units": units,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if guest is not UNSET:
            field_dict["guest"] = guest
        if hold_hours is not UNSET:
            field_dict["holdHours"] = hold_hours

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.unit_block_create_request_guest import UnitBlockCreateRequestGuest
        from ..models.unit_block_create_request_units_item import UnitBlockCreateRequestUnitsItem
        d = dict(src_dict)
        type_ = UnitBlockCreateRequestType(d.pop("type"))




        start_date = isoparse(d.pop("startDate")).date()




        end_date = isoparse(d.pop("endDate")).date()




        units = []
        _units = d.pop("units")
        for units_item_data in (_units):
            units_item = UnitBlockCreateRequestUnitsItem.from_dict(units_item_data)



            units.append(units_item)


        reason = d.pop("reason", UNSET)

        _guest = d.pop("guest", UNSET)
        guest: UnitBlockCreateRequestGuest | Unset
        if isinstance(_guest,  Unset):
            guest = UNSET
        else:
            guest = UnitBlockCreateRequestGuest.from_dict(_guest)




        hold_hours = d.pop("holdHours", UNSET)

        unit_block_create_request = cls(
            type_=type_,
            start_date=start_date,
            end_date=end_date,
            units=units,
            reason=reason,
            guest=guest,
            hold_hours=hold_hours,
        )

        return unit_block_create_request

