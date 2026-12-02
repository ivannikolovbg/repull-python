from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="BulkUpdateExpediaListingRatesBodyUpdatesItem")



@_attrs_define
class BulkUpdateExpediaListingRatesBodyUpdatesItem:
    """ 
        Attributes:
            start (datetime.date):
            end (datetime.date):
            days (list[str] | Unset):
            rate (float | Unset):
            min_stay (int | Unset):
            max_stay (int | Unset):
            closed (bool | Unset):
            closed_to_arrival (bool | Unset):
            closed_to_departure (bool | Unset):
            rate_plan_ids (list[str] | Unset):
     """

    start: datetime.date
    end: datetime.date
    days: list[str] | Unset = UNSET
    rate: float | Unset = UNSET
    min_stay: int | Unset = UNSET
    max_stay: int | Unset = UNSET
    closed: bool | Unset = UNSET
    closed_to_arrival: bool | Unset = UNSET
    closed_to_departure: bool | Unset = UNSET
    rate_plan_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        start = self.start.isoformat()

        end = self.end.isoformat()

        days: list[str] | Unset = UNSET
        if not isinstance(self.days, Unset):
            days = self.days



        rate = self.rate

        min_stay = self.min_stay

        max_stay = self.max_stay

        closed = self.closed

        closed_to_arrival = self.closed_to_arrival

        closed_to_departure = self.closed_to_departure

        rate_plan_ids: list[str] | Unset = UNSET
        if not isinstance(self.rate_plan_ids, Unset):
            rate_plan_ids = self.rate_plan_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "start": start,
            "end": end,
        })
        if days is not UNSET:
            field_dict["days"] = days
        if rate is not UNSET:
            field_dict["rate"] = rate
        if min_stay is not UNSET:
            field_dict["minStay"] = min_stay
        if max_stay is not UNSET:
            field_dict["maxStay"] = max_stay
        if closed is not UNSET:
            field_dict["closed"] = closed
        if closed_to_arrival is not UNSET:
            field_dict["closedToArrival"] = closed_to_arrival
        if closed_to_departure is not UNSET:
            field_dict["closedToDeparture"] = closed_to_departure
        if rate_plan_ids is not UNSET:
            field_dict["ratePlanIds"] = rate_plan_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        start = isoparse(d.pop("start")).date()




        end = isoparse(d.pop("end")).date()




        days = cast(list[str], d.pop("days", UNSET))


        rate = d.pop("rate", UNSET)

        min_stay = d.pop("minStay", UNSET)

        max_stay = d.pop("maxStay", UNSET)

        closed = d.pop("closed", UNSET)

        closed_to_arrival = d.pop("closedToArrival", UNSET)

        closed_to_departure = d.pop("closedToDeparture", UNSET)

        rate_plan_ids = cast(list[str], d.pop("ratePlanIds", UNSET))


        bulk_update_expedia_listing_rates_body_updates_item = cls(
            start=start,
            end=end,
            days=days,
            rate=rate,
            min_stay=min_stay,
            max_stay=max_stay,
            closed=closed,
            closed_to_arrival=closed_to_arrival,
            closed_to_departure=closed_to_departure,
            rate_plan_ids=rate_plan_ids,
        )


        bulk_update_expedia_listing_rates_body_updates_item.additional_properties = d
        return bulk_update_expedia_listing_rates_body_updates_item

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
