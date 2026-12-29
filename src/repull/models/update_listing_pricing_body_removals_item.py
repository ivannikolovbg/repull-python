from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="UpdateListingPricingBodyRemovalsItem")



@_attrs_define
class UpdateListingPricingBodyRemovalsItem:
    """ 
        Attributes:
            start_date (datetime.date):
            end_date (datetime.date):
     """

    start_date: datetime.date
    end_date: datetime.date





    def to_dict(self) -> dict[str, Any]:
        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "startDate": start_date,
            "endDate": end_date,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        start_date = isoparse(d.pop("startDate")).date()




        end_date = isoparse(d.pop("endDate")).date()




        update_listing_pricing_body_removals_item = cls(
            start_date=start_date,
            end_date=end_date,
        )

        return update_listing_pricing_body_removals_item

