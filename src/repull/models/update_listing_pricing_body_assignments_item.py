from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="UpdateListingPricingBodyAssignmentsItem")



@_attrs_define
class UpdateListingPricingBodyAssignmentsItem:
    """ 
        Attributes:
            rule_group_id (str):
            start_date (datetime.date):
            end_date (datetime.date):
     """

    rule_group_id: str
    start_date: datetime.date
    end_date: datetime.date





    def to_dict(self) -> dict[str, Any]:
        rule_group_id = self.rule_group_id

        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "ruleGroupId": rule_group_id,
            "startDate": start_date,
            "endDate": end_date,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rule_group_id = d.pop("ruleGroupId")

        start_date = isoparse(d.pop("startDate")).date()




        end_date = isoparse(d.pop("endDate")).date()




        update_listing_pricing_body_assignments_item = cls(
            rule_group_id=rule_group_id,
            start_date=start_date,
            end_date=end_date,
        )

        return update_listing_pricing_body_assignments_item

