from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.group_hold_create_request_status import GroupHoldCreateRequestStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.group_hold_create_request_units_item import GroupHoldCreateRequestUnitsItem





T = TypeVar("T", bound="GroupHoldCreateRequest")



@_attrs_define
class GroupHoldCreateRequest:
    """ 
        Attributes:
            name (str):  Example: Feather offsite.
            start_date (datetime.date): First held night. Example: 2027-03-10.
            end_date (datetime.date): The day after the last held night. Example: 2027-03-12.
            units (list[GroupHoldCreateRequestUnitsItem]):
            status (GroupHoldCreateRequestStatus | Unset):  Default: GroupHoldCreateRequestStatus.TENTATIVE.
            group_code (str | Unset): An existing group in the PMS to attach the hold to. Cloudbeds requires a group;
                omitted, one is created where the account allows it.
     """

    name: str
    start_date: datetime.date
    end_date: datetime.date
    units: list[GroupHoldCreateRequestUnitsItem]
    status: GroupHoldCreateRequestStatus | Unset = GroupHoldCreateRequestStatus.TENTATIVE
    group_code: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.group_hold_create_request_units_item import GroupHoldCreateRequestUnitsItem
        name = self.name

        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()

        units = []
        for units_item_data in self.units:
            units_item = units_item_data.to_dict()
            units.append(units_item)



        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        group_code = self.group_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "startDate": start_date,
            "endDate": end_date,
            "units": units,
        })
        if status is not UNSET:
            field_dict["status"] = status
        if group_code is not UNSET:
            field_dict["groupCode"] = group_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_hold_create_request_units_item import GroupHoldCreateRequestUnitsItem
        d = dict(src_dict)
        name = d.pop("name")

        start_date = isoparse(d.pop("startDate")).date()




        end_date = isoparse(d.pop("endDate")).date()




        units = []
        _units = d.pop("units")
        for units_item_data in (_units):
            units_item = GroupHoldCreateRequestUnitsItem.from_dict(units_item_data)



            units.append(units_item)


        _status = d.pop("status", UNSET)
        status: GroupHoldCreateRequestStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = GroupHoldCreateRequestStatus(_status)




        group_code = d.pop("groupCode", UNSET)

        group_hold_create_request = cls(
            name=name,
            start_date=start_date,
            end_date=end_date,
            units=units,
            status=status,
            group_code=group_code,
        )

        return group_hold_create_request

